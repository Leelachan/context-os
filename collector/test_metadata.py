import psutil

from activity.metadata import get_application_metadata

process = psutil.Process()

print(get_application_metadata(process))