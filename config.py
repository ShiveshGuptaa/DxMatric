# Define config as a nested dictionary
API_TOKEN = "Ka_V9M8OTjO5FeHsxj_0Jg"
BASE_URL = "https://consumer-pharmeasy.instana.io"
metric_list = [
    {
        "name": "OMS METRICS",
        "services": [
            {
                "name": "prod-core-oms",
                "endpoints": [
                    "GET /sample-details",
                    "GET /report-page-details/{token}",
                    "PUT /api/v1/order",
                    "DELETE /api/v1/order/{externalOrderId}/cancel",
                    "GET /report/{token}",
                    "POST /v1/patients/report-async",
                    "GET /api/v1/barcodes/check-uniqueness",
                    "POST /api/v1/order",
                    "GET /api/v1/orders/patients/{mappingPatientId}",
                    "GET /api/v1/documents/{type}/{fileName}/download",
                    "GET /api/v1/order-status-summary",
                    "GET /api/v1/order-list",
                    "GET /api/v1/documents/{type}/upload",
                    "GET /api/v1/orders/{externalOrderId}",
                    "PUT /api/v1/orders/{orderId}/categories/{category}",
                    "GET /api/v1/chn/patients/{patientId}",
                    "PUT /api/v1/chn/patients/{patientId}",
                    "POST /v1/patients/report-status",
                    "GET /api/v1/ctl/patients/{patientId}",
                    "GET /api/v1/orders/leads/{leadId}",
                    "POST /api/v1/ctl/patients/{patientId}/refund",
                    "POST /api/v1/ctl/patients/{patientId}/lead"
                ]
            },
            {
                "name": "prod-uapservice",
                "endpoints": [
                    "GET /orderlist",
                    "GET /api/v1/order-list",
                    "GET /patientdetails",
                    "GET /api/v1/orders/{orderId}"
                ]
            },
            {
                "name": "prod-order-listing",
                "endpoints": [
                    "POST /chatbot/fetch_barcode_details"
                ]
            }
        ]
    }
]

