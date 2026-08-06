from activity.metadata import get_application_metadata


class ApplicationRegistry:

    def __init__(self):
        self._cache = {}

    def get(self, process):

        exe_name = process.name()

        if exe_name in self._cache:
            return self._cache[exe_name]

        metadata = get_application_metadata(process)

        self._cache[exe_name] = metadata

        return metadata

    def cache_size(self):
        return len(self._cache)

    def clear(self):
        self._cache.clear()