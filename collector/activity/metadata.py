import os
import win32api


def get_application_metadata(process):
    """
    Extract metadata from a Windows executable.

    Returns:
        {
            "friendly_name": ...,
            "company": ...,
            "product": ...,
            "version": ...,
            "path": ...
        }
    """

    try:
        exe_path = process.exe()

    except Exception:

        return {
            "friendly_name": process.name(),
            "company": "Unknown",
            "product": process.name(),
            "version": "Unknown",
            "path": "Unknown"
        }

    metadata = {
        "friendly_name": process.name(),
        "company": "Unknown",
        "product": process.name(),
        "version": "Unknown",
        "path": exe_path
    }

    try:

        info = win32api.GetFileVersionInfo(exe_path, "\\")

        ms = info["FileVersionMS"]
        ls = info["FileVersionLS"]

        metadata["version"] = "{}.{}.{}.{}".format(
            win32api.HIWORD(ms),
            win32api.LOWORD(ms),
            win32api.HIWORD(ls),
            win32api.LOWORD(ls)
        )

        lang, codepage = win32api.GetFileVersionInfo(
            exe_path,
            r"\VarFileInfo\Translation"
        )[0]

        string_path = (
            f"\\StringFileInfo\\{lang:04X}{codepage:04X}\\"
        )

        def read_string(name):
            try:
                return win32api.GetFileVersionInfo(
                    exe_path,
                    string_path + name
                )
            except Exception:
                return None

        file_description = read_string("FileDescription")
        company_name = read_string("CompanyName")
        product_name = read_string("ProductName")

        if file_description:
            metadata["friendly_name"] = file_description

        if company_name:
            metadata["company"] = company_name

        if product_name:
            metadata["product"] = product_name

    except Exception:
        pass

    return metadata