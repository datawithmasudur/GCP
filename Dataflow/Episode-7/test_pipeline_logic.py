import json
import apache_beam as beam
from apache_beam.runners.direct.direct_runner import BundleBasedDirectRunner
from apache_beam.testing import test_pipeline
from apache_beam.testing.util import assert_that, equal_to
from pubsub_pipeline_with_dlq import ParseMessage, GOOD_TAG, BAD_TAG


def test_pipeline_splits_good_and_bad():
    good_message = json.dumps({'product': 'Mouse', 'sales': 25.50}).encode('utf-8')
    bad_message = b'not valid json'

    with test_pipeline.TestPipeline(runner=BundleBasedDirectRunner()) as pipeline:
        results = (
            pipeline
            | 'Create Test Data' >> beam.Create([good_message, bad_message])
            | 'Parse and Validate' >> beam.ParDo(ParseMessage()).with_outputs(
                GOOD_TAG, BAD_TAG)
        )

        # Check the good path
        good_products = results[GOOD_TAG] | 'Extract Product' >> beam.Map(
            lambda record: record['product'])
        assert_that(good_products, equal_to(['Mouse']), label='Check Good Data')

        # Check the bad path: the original message is saved
        bad_raw = results[BAD_TAG] | 'Extract Raw Message' >> beam.Map(
            lambda record: record['raw_message'])
        assert_that(bad_raw, equal_to(['not valid json']), label='Check Bad Data')

        # Check the bad path: an error reason is saved
        bad_has_error = results[BAD_TAG] | 'Check Error Exists' >> beam.Map(
            lambda record: bool(record['error']))
        assert_that(bad_has_error, equal_to([True]), label='Check Error Reason')


def test_missing_field_goes_to_bad_path():
    missing_field = json.dumps({'product': 'Laptop'}).encode('utf-8')

    with test_pipeline.TestPipeline(runner=BundleBasedDirectRunner()) as pipeline:
        results = (
            pipeline
            | 'Create Test Data' >> beam.Create([missing_field])
            | 'Parse and Validate' >> beam.ParDo(ParseMessage()).with_outputs(
                GOOD_TAG, BAD_TAG)
        )

        bad_errors = results[BAD_TAG] | 'Extract Error' >> beam.Map(
            lambda record: record['error'])
        assert_that(bad_errors, equal_to(['Missing required field']),
                    label='Check Missing Field Error')

        good_count = results[GOOD_TAG] | 'Count Good' >> beam.combiners.Count.Globally()
        assert_that(good_count, equal_to([0]), label='Check No Good Data')