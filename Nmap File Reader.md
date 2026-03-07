# Nmap File Reader
This program is designed to take any readable file, extract information from it, and then use relevant information to conduct a series of Nmap scans. The program has five files associated with it:
- check_file.py
- data_gatherer.py
- scan_builder.py
- nmap_file_reader.py
- nmap_reader_gui.py

These five files form the codebase for all necessary functions of the program and are designed to work modularly. All program code is contained in these files and in-code documentation is present for ease-of-use and readability.

## check_file.py
```Python
def string_type(item) -> bool
```
This function checks to see if the provided variable is actually a string and returns ```True``` if the variable is a string or ```False``` if the variable is not a string.

```Python
def name_long_enough(filename: str) -> bool
```
This function ensures that the filename provided to the program is at least long enough to accomodate one unicode symbol and a file extension (i.e. .txt or .doc) and will return ```True``` if the filename is long enough or ```False``` if it is not.

```Python
def has_right_extension(filename: str) -> bool
```
This function ensures that the file has an approved extension type (i.e. .txt or .doc) and returns ```True``` if the file has an acceptable extension or ```False``` if it does not.

```Python
def check_file(filename: str) -> bool
```
This function combines the functionality of all previous functions in the file, running the provided filename through a series of checks to make sure that it is able to be parsed by the data_gatherer.py file's functions.
This function is the only publicly called function from check_file.py in the whole program, the rest are all used internally by check_file.py
If the filename variable passes all required checks, the function will return ```True```, else if any of the checks fail, it will return ```False```.

## data_gatherer.py
```Python
from check_file import check_file
import re
```
data_gatherer.py requires both of these to function properly. Without them, the program cannot function properly and will return errors.

```Python
def get_master_list() -> list[str]
```
Returns the current master list of all relevant pieces of data gathered from the provided file. This includes scan types, ports, IP addresses, domain names, timeout values, and timing flags. This function is not used by the program in its unaltered state, but is included in case of further development.

```Python
def get_ip_list() -> list[str]
```
Returns the current list of IP addresses gathered from the provided file.

```Python
def get_port_list() -> list[str]
```
Returns the current list of port numbers gathered from the provided file.

```Python
def get_scan_list() -> list[str]
```
Returns the current list of scan flags gathered from the provided file.

```Python
def get_timing_list() -> list[str]
```
Returns the current list of timing flags (i.e. -T5) gathered from the provided file.

```Python
def get_timeout_list() -> list[str]
```
Returns the current list of timeout values gathered from the provided file.

```Python
def in_scan_types(item: str) -> bool
```
Checks to see if the provided variable is a valid scan flag.

```Python
def in_ip_list(item: str) -> bool
```
Checks to see if the provided variable is in the current list of gathered IP addresses.

```Python
def in_port_list(item: str) -> bool
```
Checks to see if the provided variable is in the current list of gathered ports.

```Python
def in_scan_list(item: str) -> bool
```
Checks to see if the provided variable is in the current list of gathered scan flags.

```Python
def in_timing_list(item: str) -> bool
```
Checks to see if the provided variable is in the list of gathered timing flags.

```Python
def in_timeout_list(item: str) -> bool
```
Checks to see if the provided variable is in the list of gathered timeout values.

```Python
def port_checker(port: str) -> bool
```
Checks to see if the provided variable is a valid port or a valid port range.

The variable will be checked for syntax indicating a port range and then the two numerical values will be compared against each other to ensure the range is properly formatted and that each value is within the valid port value limit (0-65535).

If there is no port range present, the numerical value will be compared to the limits of possible ports (0-65535).

```Python
def ip_checker(ip: str) -> bool
```
Checks to see if the provided variable is a properly formatted IP address, that all octets (i.e. 192 or 1 from 192.1.1.1) are within legal numerical ranges, and will also check for IP address subnets (i.e. /24 from 192.1.1.1/24), and IP address ranges (i.e. 192.1.1.1-192.1.1.10).

```Python
def domain_checker(domain: str) -> bool
```
Checks to see if the provided variable is a properly formatted domain name.

```Python
def timeout_checker(timeout: str) -> int
```
Returns the numerical value of a properly formatted timeout value. Due to the need to differentiate between port numbers and timeout values, all timeout values will be checked for a ```t:``` prefix (i.e. t:10 is a timeout of ten seconds). The ```t:``` is stripped from the string and the numerical value is preserved and returned.

```Python
def parse_file(filename: str) -> None
```
This function reads through the provided file line by line, extracting all relevant information and checking the validity of that information through the use of the previously listed functions. All relevant information is then stored in respective lists (i.e. ip_list for IP addresses).

## scan_builder.py

```Python
import data_gatherer
import nmap
```
This program uses functions from the local data_gatherer.py file and also the open-source python-nmap library. It is necessary to have python-nmap properly installed and have the original Nmap program installed in order to run this program.

```Python
def get_go_list() -> list[str]
```
Returns the current list of built scans that will be outputted to the ```nmap.PortScanner().scan()``` function.

```Python
def build_scans() -> None
```
This function takes all of the information gathered from the file and uses that information to build as many complete scans as possible. No incomplete scans will be built and any leftover data will go unused by the program.

```Python
def output_scans() -> None
```
This function prints the results of the scans in raw XML format.

## nmap_file_reader.py

```Python
from sys import argv
from check_file import check_file
from data_gatherer import parse_file
from scan_builder import build_scans, output_scans
```
```argv``` allows the program to take a command line argument to be used as the name of the file so that the program can be run from a shell.

The other functions imported are the minimum necessary functions that need to be called in this file in order to ensure that the program works as expected.

```Python
def read_file(filename: str) -> None
```
This function is intended to be called in another file (e.g. ```nmap_file_reader.read_file("example filename")```) and is otherwise unused if the program is called from the command line.

## nmap_reader_gui.py
```Python
import PySide6.QtWidgets as pyq
from PySide6.QtCore import Qt
from check_file import check_file
from data_gatherer import parse_file
from scan_builder import build_scans, output_scans
```
The functions imported are the minimum necessary functions to allow the GUI to function and provide proper output.

```Python
class MainWindow(pyq.QMainWindow)
```
This class serves as the main window for the program and allows the user to input a filename for parsing.

```Python
def __init__(self: pyq.QMainWindow) -> None
```
This creates a new instance of the ```MainWindow``` class and sets up the GUI as necessary for the program to function correctly.

```Python
def read(self: pyq.QMainWindow) -> None
```
This takes the input from the textbox in the main window and then uses that as the filename input in order to check and parse the file and then output the results of the scans.

```Python
def open_window(self: pyq.QMainWindow, text: str) -> None
```
This function creates a new instance of ```OutputWindow``` which is the GUI window used to display the scan output and opens it so that it is visible to the user.

```Python
class OutputWindow(pyq.QMainWindow)
```
This is the class of the secondary window pop up that contains the results of the nmap scans.

```Python
def __init__(self: pyq.QMainWindow)
```
This creates a new instance of the ```OutputWindow``` class.

```Python
def add_text(self: pyq.QMainWindow, new_text: str) -> None
```
This function sets the existing ```QLabel``` in the ```OutputWindow``` instance to the text of the nmap scan results.

```Python
def run_gui() -> None
```
This starts the GUI program and causes a new instance of ```MainWindow``` to open, thus allowing user interaction with the GUI version of the program.

## Important Notes

In order to run this program, a valid version of <a href="https://www.python.org/downloads/">Python</a> 3.x is required.

In addition, the ```nmap```, ```re```, and ```sys``` modules must be available.

The ```re``` and ```sys``` modules should already be installed as part of a typical Python installation.

The ```nmap``` module must be installed as ```python-nmap``` to ensure the correct version such as ```py -m pip install python-nmap``` on Windows systems.

The official <a href="https://nmap.org/download">Nmap</a> program must also be installed on the system in order for the program to run properly.

In addition, Nmap, Python, and the Python Scripts folder must be added to the user or system PATH in order for this program to function correctly.

## Potential Issues

Certain Nmap scans require administrative or sudo privileges to run. If the account running the scans does not possess these permissions, then certain scans will not be run.

## Using the Program

The program has two main modes of usage: CLI and GUI. The CLI version is run from the command line and returns the output to the command line. The GUI version is run from the GUI and outputs the results of the scans to a dedicated GUI window. Both perform scans in exactly the same manner, so the output should be completely congruent between the two modes.

### CLI
To use the CLI version, navigate to where the file ```nmap_file_reader.py``` is located and use ```python3 nmap_file_reader.py <filename>``` in your command line to run the program where ```<filename>``` is the name of your file.

### GUI
To use the GUI version, navigate to where the file ```nmap_file_reader.py``` is located and use ```python3 nmap_file_reader.py gui``` in your command line to start the GUI. After this, simply enter in the name of the file you wish to parse and click the ```Run``` button. This will start the scanning process and a new window should pop up containing the results of your scan.

## Changelog
### Beta v0.2.1
- Clarified licensing information
### Beta v0.2
- Added graphical user interface
### Beta v0.1
- Added command line interface functionality

## Planned Updates
- Human-readable output
- Polished GUI
- Output type selection

## Licenses
This <b>application</b> is licensed under the <b>Apache License 2.0</b>

The Apache License 2.0 can be accessed at https://www.apache.org/licenses/LICENSE-2.0

See LICENSE.txt for the full text of the Apache License 2.0 License

### PySide6 License
PySide6 is licensed under the GNU Lesser General Public License version 3 (LGPLv3)

The LGPLv3 license can be accessed at https://www.gnu.org/licenses/lgpl-3.0

See PySide6_LICENSE.txt for the full text of the LGPLv3 License