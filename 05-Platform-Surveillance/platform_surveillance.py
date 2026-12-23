"""Collect CPU, memory, disk, network, and process information into a log."""

from pathlib import Path
from datetime import datetime
import argparse
import time
import psutil


def collect_report(output_directory: Path) -> Path:
    output_directory.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    report_path = output_directory / f"system_report_{timestamp}.log"

    # A short interval gives psutil a meaningful CPU percentage sample.
    psutil.cpu_percent(interval=0.5)
    memory = psutil.virtual_memory()
    network = psutil.net_io_counters()

    with report_path.open("w", encoding="utf-8") as report:
        report.write("SYSTEM SURVEILLANCE REPORT\n")
        report.write(f"Generated: {datetime.now().isoformat(timespec='seconds')}\n")
        report.write("=" * 72 + "\n\n")

        report.write("CPU\n")
        report.write(f"Logical cores: {psutil.cpu_count(logical=True)}\n")
        report.write(f"CPU usage: {psutil.cpu_percent()}%\n\n")

        report.write("MEMORY\n")
        report.write(f"Total: {memory.total} bytes\n")
        report.write(f"Available: {memory.available} bytes\n")
        report.write(f"Used: {memory.percent}%\n\n")

        report.write("DISK\n")
        for partition in psutil.disk_partitions(all=False):
            try:
                usage = psutil.disk_usage(partition.mountpoint)
                report.write(
                    f"{partition.mountpoint}: {usage.percent}% used "
                    f"({usage.used}/{usage.total} bytes)\n"
                )
            except (PermissionError, OSError):
                report.write(f"{partition.mountpoint}: access unavailable\n")
        report.write("\nNETWORK\n")
        report.write(f"Bytes sent: {network.bytes_sent}\n")
        report.write(f"Bytes received: {network.bytes_recv}\n\n")

        report.write("RUNNING PROCESSES\n")
        for process in psutil.process_iter(
            ["pid", "name", "username", "status", "memory_percent"]
        ):
            try:
                info = process.info
                report.write(
                    f"PID={info.get('pid')} | Name={info.get('name')} | "
                    f"User={info.get('username')} | Status={info.get('status')} | "
                    f"Memory={info.get('memory_percent', 0):.2f}%\n"
                )
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                continue

    return report_path


def main():
    parser = argparse.ArgumentParser(description="Generate system monitoring reports")
    parser.add_argument("--output", type=Path, default=Path("system_logs"),
                        help="Folder to store reports")
    parser.add_argument("--interval", type=int, default=0,
                        help="Repeat interval in minutes; 0 means run once")
    args = parser.parse_args()

    if args.interval < 0:
        parser.error("--interval must be zero or a positive number")

    try:
        while True:
            report = collect_report(args.output)
            print(f"Report created: {report}")
            if args.interval == 0:
                break
            print(f"Next report in {args.interval} minute(s). Press Ctrl+C to stop.")
            time.sleep(args.interval * 60)
    except KeyboardInterrupt:
        print("\nMonitoring stopped.")


if __name__ == "__main__":
    main()
