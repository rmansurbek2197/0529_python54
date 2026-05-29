import psutil
import os
import time
import matplotlib.pyplot as plt

def get_memory_usage():
    return psutil.virtual_memory().percent

def get_swap_memory_usage():
    return psutil.swap_memory().percent

def get_cpu_usage():
    return psutil.cpu_percent()

def get_disk_usage():
    return psutil.disk_usage('/').percent

def monitor_memory():
    memory_usage_history = []
    swap_memory_usage_history = []
    cpu_usage_history = []
    disk_usage_history = []
    time_history = []

    for i in range(60):
        memory_usage = get_memory_usage()
        swap_memory_usage = get_swap_memory_usage()
        cpu_usage = get_cpu_usage()
        disk_usage = get_disk_usage()
        memory_usage_history.append(memory_usage)
        swap_memory_usage_history.append(swap_memory_usage)
        cpu_usage_history.append(cpu_usage)
        disk_usage_history.append(disk_usage)
        time_history.append(i)
        time.sleep(1)

    plt.figure(figsize=(10, 6))
    plt.plot(time_history, memory_usage_history, label='Memory Usage')
    plt.plot(time_history, swap_memory_usage_history, label='Swap Memory Usage')
    plt.plot(time_history, cpu_usage_history, label='CPU Usage')
    plt.plot(time_history, disk_usage_history, label='Disk Usage')
    plt.xlabel('Time (s)')
    plt.ylabel('Usage (%)')
    plt.title('System Resource Usage')
    plt.legend()
    plt.show()

if __name__ == '__main__':
    monitor_memory()
    while True:
        print('Memory Usage: {}%'.format(get_memory_usage()))
        print('Swap Memory Usage: {}%'.format(get_swap_memory_usage()))
        print('CPU Usage: {}%'.format(get_cpu_usage()))
        print('Disk Usage: {}%'.format(get_disk_usage()))
        time.sleep(1)