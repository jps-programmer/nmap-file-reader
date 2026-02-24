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

import data_gatherer
import nmap

go_list: list[str] = []

def get_go_list() -> list[str]:

    """Returns the current list of scans that have been built

    Args:
        None
    Returns:
        list (str): The current list of scans that has been built
    """

    return go_list

def build_scans() -> None:

    """Builds a list of scans to be run

    Args:
        None
    Returns:
        None
    """

    i: int = 0

    for item in data_gatherer.get_scan_list():
        if item in ["-F","-sn","-sL"]:
            go_list.append(["",None,item,False,30])
        else:
            go_list.append(["","",item,False,30])
    
    for item in data_gatherer.get_ip_list():
        if go_list[i][0] == "":
            go_list[i][0] = item
        if (i + 1) == len(go_list):
            break
        i += 1

    i = 0

    for item in data_gatherer.get_port_list():
        if go_list[i][1] != None:
            go_list[i][1] = item
        if (i + 1) == len(go_list):
            break
        i += 1

    i = 0

    for item in data_gatherer.get_timeout_list():
        go_list[i][4] = item
        if (i + 1) == len(go_list):
            break
        i += 1

    i = 0

    for item in data_gatherer.get_timing_list():
        go_list[i][2] += (" " + item)
        if (i + 1) == len(go_list):
            break
        i += 1

def output_scans(gui: int) -> None:

    """Prints the results of each nmap scan

    Args:
        None
    Returns:
        None
    """
    if gui == 0:
        for item in go_list:
            print(scanner.scan(item[0],item[1],item[2],item[3],item[4]))
        return None
    elif gui == 1:
        scans_string = ""
        for item in go_list:
            scans_string += f"{scanner.scan(item[0],item[1],item[2],item[3],item[4])}\n\n"
        return scans_string

scanner = nmap.PortScanner()
