# Resource Loader

A Python tool for interactively controlling CPU and RAM usage on your system. Useful for testing system behavior under load, stress testing, or resource monitoring.

## Features

- **CPU Load Control**: Start/stop multiple CPU-intensive processes
- **RAM Allocation**: Allocate and release memory in MB increments
- **Resource Monitoring**: Display current CPU and RAM usage statistics
- **Interactive CLI**: Simple command-line interface for easy operation

## Prerequisites

- Python 3.x
- `psutil` library (for system monitoring)

## Installation

1. Install the required dependency:

```bash
pip install psutil
```

## Usage

### Running the Resource Loader

Simply run the script:

```bash
python resource_loader.py
```

The interactive prompt will appear, and you can start entering commands.

### Available Commands

| Command | Description | Example |
|---------|-------------|---------|
| `cpu <num_threads>` | Start CPU load threads | `cpu 4` |
| `ram <mb>` | Allocate RAM in MB | `ram 500` |
| `stop_cpu` | Stop all CPU load threads | `stop_cpu` |
| `release_ram` | Release all allocated RAM | `release_ram` |
| `monitor` | Show current CPU and RAM usage | `monitor` |
| `exit` | Quit the script (automatically cleans up) | `exit` |

### Example Session

```
Resource Loader: Control CPU/RAM usage interactively.
Commands:
  cpu <num_threads>  : Start <num_threads> CPU load threads (e.g., cpu 4)
  ram <mb>           : Allocate <mb> MB of RAM (e.g., ram 500)
  stop_cpu           : Stop all CPU loads
  release_ram        : Release all allocated RAM
  monitor            : Show current usage
  exit               : Quit the script

> cpu 2
Started 2 CPU load threads. Total active: 2

> ram 1000
Allocated 1000 MB. Total allocated: 1000.0 MB

> monitor
Current CPU usage: 45.2%
Current RAM usage: 68.5% (Used: 5.48 GB / Total: 8.00 GB)

> stop_cpu
Stopped all CPU load threads.

> release_ram
Released all allocated memory.

> exit
Exiting...
```

## Notes

- The script automatically cleans up all resources (stops CPU threads and releases RAM) when you exit using `exit` or `Ctrl+C`
- Be careful when allocating large amounts of RAM or starting many CPU threads, as this can impact system performance
- Use `monitor` regularly to check current resource usage

## Error Handling

- Invalid commands will display an error message
- Invalid numbers will prompt you to enter an integer
- Keyboard interrupts (Ctrl+C) are handled gracefully with automatic cleanup

