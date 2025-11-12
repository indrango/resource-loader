import sys
import time
import multiprocessing
import psutil  # For monitoring; install if needed: pip install psutil

# Global variables for control
allocated_memory = []  # List to hold memory chunks
cpu_processes = []     # List of CPU load processes

def cpu_load():
    """Busy loop to consume CPU."""
    while True:
        pass  # Infinite loop doing nothing but burning CPU cycles

def start_cpu_load(num_threads):
    """Start multiple processes to increase CPU usage."""
    global cpu_processes
    for _ in range(num_threads):
        p = multiprocessing.Process(target=cpu_load)
        p.start()
        cpu_processes.append(p)
    print(f"Started {num_threads} CPU load threads. Total active: {len(cpu_processes)}")

def stop_cpu_load():
    """Stop all CPU load processes."""
    global cpu_processes
    for p in cpu_processes:
        p.terminate()
    cpu_processes = []
    print("Stopped all CPU load threads.")

def allocate_ram(mb):
    """Allocate memory in MB."""
    global allocated_memory
    chunk_size = mb * 1024 * 1024  # Bytes
    allocated_memory.append(bytearray(chunk_size))
    print(f"Allocated {mb} MB. Total allocated: {sum(len(chunk) for chunk in allocated_memory) / (1024 * 1024)} MB")

def release_ram():
    """Release all allocated memory."""
    global allocated_memory
    allocated_memory = []
    print("Released all allocated memory.")

def monitor_usage():
    """Display current CPU and RAM usage."""
    cpu_percent = psutil.cpu_percent()
    ram = psutil.virtual_memory()
    print(f"Current CPU usage: {cpu_percent}%")
    print(f"Current RAM usage: {ram.percent}% (Used: {ram.used / (1024 * 1024 * 1024):.2f} GB / Total: {ram.total / (1024 * 1024 * 1024):.2f} GB)")

def main():
    print("Resource Loader: Control CPU/RAM usage interactively.")
    print("Commands:")
    print("  cpu <num_threads>  : Start <num_threads> CPU load threads (e.g., cpu 4)")
    print("  ram <mb>           : Allocate <mb> MB of RAM (e.g., ram 500)")
    print("  stop_cpu           : Stop all CPU loads")
    print("  release_ram        : Release all allocated RAM")
    print("  monitor            : Show current usage")
    print("  exit               : Quit the script")

    while True:
        try:
            command = input("> ").strip().lower()
            parts = command.split()

            if not parts:
                continue
            elif parts[0] == "cpu" and len(parts) == 2:
                num_threads = int(parts[1])
                start_cpu_load(num_threads)
            elif parts[0] == "ram" and len(parts) == 2:
                mb = int(parts[1])
                allocate_ram(mb)
            elif parts[0] == "stop_cpu":
                stop_cpu_load()
            elif parts[0] == "release_ram":
                release_ram()
            elif parts[0] == "monitor":
                monitor_usage()
            elif parts[0] == "exit":
                print("Exiting...")
                stop_cpu_load()
                release_ram()
                sys.exit(0)
            else:
                print("Invalid command. Try again.")
        except ValueError:
            print("Invalid number. Please enter an integer.")
        except KeyboardInterrupt:
            print("\nKeyboard interrupt detected. Cleaning up...")
            stop_cpu_load()
            release_ram()
            sys.exit(0)
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()