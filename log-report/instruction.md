Analyze the Apache-style `access.log` file in the working directory and generate a JSON summary report.

Success criteria:

1. Write the report to `/app/out.json`.
2. The output must be valid JSON.
3. The JSON object must contain the following fields:
   - `total_requests`: the total number of requests in the log.
   - `unique_ips`: the number of unique client IP addresses.
   - `top_path`: the most frequently requested request path.
4. `total_requests` and `unique_ips` must be integers.
5. `top_path` must be a string.
6. The report must accurately reflect the contents of `access.log`.