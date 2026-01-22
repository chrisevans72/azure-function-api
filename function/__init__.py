import json
import logging

import azure.functions as func


def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("HTTP trigger function processed a request.")

    name = req.params.get("name")
    if not name:
        try:
            req_body = req.get_json()
        except ValueError:
            req_body = {}

        name = req_body.get("name")

    if name:
        return func.HttpResponse(
            json.dumps({"message": f"Hello, {name}!"}),
            status_code=200,
            mimetype="application/json"
        )

    return func.HttpResponse(
        json.dumps({"error": "Please provide a name in query string or body"}),
        status_code=400,
        mimetype="application/json"
    )
