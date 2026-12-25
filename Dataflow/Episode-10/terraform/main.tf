terraform {
  required_providers {
    google = { source = "hashicorp/google"
    version = "8.12.0" }
  }
}

provider "google" {
  project = var.project_id
  region  = var.region
}

# Storage bucket for Dataflow temp and staging files
resource "google_storage_bucket" "dataflow_bucket" {
  name                        = "${var.project_id}-dataflow-tf"
  location                    = var.region
  uniform_bucket_level_access = true
  force_destroy               = true
}

# Pub/Sub topic and subscription
resource "google_pubsub_topic" "sales_events" {
  name = "sales-events-tf"
}

resource "google_pubsub_subscription" "sales_events_sub" {
  name  = "sales-events-tf-sub"
  topic = google_pubsub_topic.sales_events.id
}

# BigQuery dataset and tables
resource "google_bigquery_dataset" "sales_dataset" {
  dataset_id                 = "sales_dataset_tf"
  location                   = "US"
  delete_contents_on_destroy = true
}

resource "google_bigquery_table" "streaming_sales" {
  dataset_id          = google_bigquery_dataset.sales_dataset.dataset_id
  table_id            = "streaming_sales"
  deletion_protection = false

  schema = jsonencode([
    { name = "product", type = "STRING", mode = "NULLABLE" },
    { name = "sales", type = "FLOAT", mode = "NULLABLE" }
  ])
}

resource "google_bigquery_table" "sales_dead_letter" {
  dataset_id          = google_bigquery_dataset.sales_dataset.dataset_id
  table_id            = "sales_dead_letter"
  deletion_protection = false

  schema = jsonencode([
    { name = "raw_message", type = "STRING", mode = "NULLABLE" },
    { name = "error", type = "STRING", mode = "NULLABLE" }
  ])
}
