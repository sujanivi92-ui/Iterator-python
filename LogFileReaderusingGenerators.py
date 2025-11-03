def log_reader(filename, keyword):
    """Yield lines from a log file that contain a specific keyword."""
    with open(filename, "r") as file:
        for line in file:
            if keyword in line:
                yield line.strip()

# Sample log file (server_logs.txt)
with open("server_logs.txt", "w") as f:
    f.write("""INFO: Server started successfully
ERROR: Database connection failed
WARNING: High memory usage detected
ERROR: User authentication failed
INFO: Request processed successfully""")

# Using the generator
log_gen = log_reader("server_logs.txt", "ERROR")

# Print all error messages
for error_line in log_gen:
    print(error_line)
