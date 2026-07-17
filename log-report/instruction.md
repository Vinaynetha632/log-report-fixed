Analyze the access log at `access.log` and save a summary report in JSON format to `/app/report.json`.

The JSON object must contain the following fields:
1. `total_requests`: The total number of requests in the log.
2. `unique_ips`: The number of unique IP addresses.
3. `top_path`: The most requested URL path.
