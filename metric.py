import requests
import datetime
import json
import csv
import smtplib
import io
import config
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from datetime import datetime

# time frame
window_size = 0
to = 0

def get_headers():
    headers = {
        "Accept": "application/json",
        "authorization": f"apiToken {config.API_TOKEN}"
    }
    return headers


def get_endpoint_metric(service_id, page, page_size):
    url = f"{config.BASE_URL}/api/application-monitoring/metrics/endpoints"
    reqBody = {
        "serviceId": service_id,
        "endpointTypes": ["HTTP"],
        "timeFrame": {
            "windowSize": window_size,
            "to": to
        },
        "metrics": [
            { "metric": "latency", "aggregation": "MEAN" },
            { "metric": "latency", "aggregation": "P95" },
            { "metric": "http.5xx", "aggregation": "SUM" },
            { "metric": "http.4xx", "aggregation": "SUM" },
            { "metric": "calls", "aggregation": "SUM" }
        ],
        "pagination": {
            "page": page,
            "pageSize": page_size
        }
    }

    formatted_metrics = {}
    
    try:
        res = requests.post(url, headers=get_headers(), json=reqBody)
        
        if res.status_code == 200:
            items = res.json().get('items')

            for item in items:
                metric = item.get('metrics')
                format_metric = {
                    "endpoint": item.get('endpoint').get('label'),
                    "count": int(metric.get('calls.sum')[0][1]),
                    "mean": int(round(metric.get('latency.mean')[0][1])),
                    "p95": int(round(metric.get('latency.p95')[0][1])),
                    "5xx": int(metric.get('http.5xx.sum')[0][1]),
                    "4xx": int(metric.get('http.4xx.sum')[0][1]),
                }
                formatted_metrics[format_metric['endpoint']] = format_metric
            
            return formatted_metrics

        else:
            print(f"Error: Received status code {res.status_code}, Url: {url}")
            return None

    except requests.exceptions.RequestException as e:
        print(f"Request: {url}, failed: {e}")
        return None


def get_service_id_by_name(service_name):
    url = f"{config.BASE_URL}/api/application-monitoring/services"
    params = {
        "nameFilter": service_name,
        "windowSize": window_size,
        "to": to
    }

    try:
        res = requests.get(url, headers=get_headers(), params=params)
        
        if res.status_code == 200:
            data = res.json()
            items = data.get('items')
            for item in items:
                if (item.get('label') == service_name):
                    service_id = item.get('id')
                    return service_id

            return None 
        else:
            print(f"Error: Received status code {res.status_code}, Url: {url}")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"Request: {url}, failed: {e}")
        return None


def get_service_metric(service):
    service_name = service['name']
    service_id = get_service_id_by_name(service_name)

    metrics = []
    endpoints_metric_dict = {}

    page = 1
    page_size = 50

    while page < 10:
        endpoints_metric = get_endpoint_metric(service_id, page, page_size)
        if (len(endpoints_metric) == 0):
            break
        endpoints_metric_dict = {**endpoints_metric_dict, **endpoints_metric}
        page = page + 1


    for endpoint in service['endpoints']:
        if endpoints_metric_dict.get(endpoint) is not None:
            metrics.append(endpoints_metric_dict[endpoint])
        else:
            print(f"Endpoint: {endpoint} is missing")
    
    return metrics


def convert_to_milliseconds(date_string):
    date_object = datetime.strptime(date_string, "%d-%m-%Y")
    milliseconds = int(date_object.timestamp() * 1000)
    return milliseconds


def take_input():
    start_date = input("Enter start date(DD-MM-YYYY): ")
    end_date = input("Enter end date(DD-MM-YYYY): ")
    start_date_ms = convert_to_milliseconds(start_date)
    end_date_ms = convert_to_milliseconds(end_date)
    global to 
    to = end_date_ms
    global window_size
    window_size = end_date_ms - start_date_ms


def print_metrics(metrics):
    for metric in metrics:
        print(f"{metric['endpoint']}, {metric['count']}, {metric['mean']}, {metric['p95']}, {metric['5xx']}, {metric['4xx']}")

    

def get_metrics():
    take_input()
    for metric in config.metric_list:
        print(f"\n{metric['name']}")
        print("...................................................................\n")
        print("Endpoint, Count, Mean, P95, 5xx, 4xx") 
        for service in metric['services']:
            formatted_metrics = get_service_metric(service)
            print_metrics(formatted_metrics)
        print("...................................................................")



if __name__ == "__main__":
    get_metrics()



