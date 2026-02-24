"""Copyright 2026 Jameson Sisk

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License."""

from sys import argv
from check_file import check_file
from data_gatherer import parse_file
from scan_builder import build_scans, output_scans
from nmap_reader_gui import run_gui

def read_file(filename: str) -> None:

    """Reads a file executed from within another program. Unused if program is executed from the command line

    Args:
        filename (str): The name of the file to be read
    Returns:
        None
    """

    if check_file(filename):
        parse_file(filename)
        build_scans()
        return output_scans(0)

if __name__ == "__main__":
    if len(argv) > 1:
        filename: str = str(argv[1])
        if filename == "gui".lower():
            run_gui()
        elif check_file(filename):
            parse_file(filename)
            build_scans()
            output_scans(0)