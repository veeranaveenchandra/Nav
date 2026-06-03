file_received = input("File received (yes/no): ")

if file_received.lower() == "yes":
    print("Start ETL Job")
else:
    print("Wait for source file")
    # Add your ETL code here