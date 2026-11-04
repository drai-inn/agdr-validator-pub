'''
This file provides the version of the package, in the format:
    major.minor.patch.spreadsheetVersion.agdrDictionaryVersion
'''

def version(spreadsheet=None):
    if not spreadsheet:
        spreadsheet = "unknown"
    nesi_version = f"1.6.2.{spreadsheet}.2026_08_25"
    return nesi_version
