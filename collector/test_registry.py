import psutil

from activity.registry import ApplicationRegistry

registry = ApplicationRegistry()

process = psutil.Process()

print(registry.get(process))
print(registry.get(process))
print(registry.get(process))

print()

print("Cache Size:", registry.cache_size())