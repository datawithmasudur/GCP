output "bucket_name" {
  value = google_storage_bucket.dataflow_bucket.name
}

output "subscription_path" {
  value = google_pubsub_subscription.sales_events_sub.id
}

output "good_table" {
  value = "${var.project_id}:${google_bigquery_dataset.sales_dataset.dataset_id}.${google_bigquery_table.streaming_sales.table_id}"
}

output "bad_table" {
  value = "${var.project_id}:${google_bigquery_dataset.sales_dataset.dataset_id}.${google_bigquery_table.sales_dead_letter.table_id}"
}
