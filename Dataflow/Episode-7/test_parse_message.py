import json
from pubsub_pipeline_with_dlq import ParseMessage


def test_parse_valid_message():
    parser = ParseMessage()
    valid_message = json.dumps({'product': 'Laptop', 'sales': 999.99}).encode('utf-8')

    results = list(parser.process(valid_message))

    assert len(results) == 1
    tagged_result = results[0]
    assert tagged_result.tag == 'good'
    assert tagged_result.value['product'] == 'Laptop'


def test_parse_invalid_message():
    parser = ParseMessage()
    broken_message = b'this is not valid json'

    results = list(parser.process(broken_message))

    assert len(results) == 1
    tagged_result = results[0]
    assert tagged_result.tag == 'bad'
    assert 'error' in tagged_result.value


def test_parse_missing_field():
    parser = ParseMessage()
    missing_field_message = json.dumps({'product': 'Laptop'}).encode('utf-8')

    results = list(parser.process(missing_field_message))

    assert len(results) == 1
    tagged_result = results[0]
    assert tagged_result.tag == 'bad'
