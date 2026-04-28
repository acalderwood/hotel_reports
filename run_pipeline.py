import subprocess

def run_step(script_name):
    print(f"\nRunning {script_name}...")
    result = subprocess.run(["python3", f"scripts/{script_name}"])

    if result.returncode != 0:
        print(f"Error running {script_name}")
        exit(1)

def main():
    print("Starting data pipeline...")

    run_step("load_data.py")
    run_step("transform_data.py")
    run_step("generate_reports.py")

    print("\nPipeline completed successfully.")


if __name__ == "__main__":
    main()
