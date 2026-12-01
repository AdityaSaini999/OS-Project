import psutil

class ProcessMonitor:
    def get_all_processes(self):
        processes = []

        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
            try:
                info = proc.info

                # Skip Windows System Idle Process (PID 0) so idle CPU time isn't flagged as an anomaly
                if info['pid'] == 0:
                    continue

                cpu = round(info['cpu_percent'] or 0.0, 2)
                mem = round(info['memory_percent'] or 0.0, 2)

                processes.append({
                    "pid": info['pid'],
                    "name": info['name'] or "Unknown",
                    "cpu_percent": cpu,
                    "memory_percent": mem
                })

            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                continue

        return processes