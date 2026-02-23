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

from check_file import check_file
import re
scan_types: list[str] = ["-A", "-sV", "-sn", "-sS", "-O", "-sT", "-sU", "-F", "-sC", "-sA", "-sW", "-sM", "-sL", "-Pn", "-PS", "-PA", "-PU", 
                         "-n", "-sX", "-sN", "-sO"]
port_flag: str = "-p"
scan_list: list[str] = []
timing_list: list[str] = []
timeout_list: list[str] = []
ip_list: list[str] = []
port_list: list[str] = []
master_list: list[str] = []

def get_master_list() -> list[str]:

    """Returns the current list of all relevant pieces of data found by the program

    Args:
        None
    Returns:
        list (str): The current list of relevant pieces of data
    """

    return master_list


def get_ip_list() -> list[str]:

    """Returns the current list of IP addresses gathered by the program

    Args:
        None
    Returns:
        list (str): The current list of IP addresses gathered by the program
    """

    return ip_list


def get_port_list() -> list[str]:

    """Returns the current list of ports gathered by the program

    Args:
        None
    Returns:
        list (str): The current list of ports gathered by the program
    """

    return port_list


def get_scan_list() -> list[str]:

    """Returns the current list of scan flags gathered by the program

    Args:
        None
    Returns:
        list (str): The current list of scan flags gathered by the program
    """

    return scan_list


def get_timing_list() -> list[str]:

    """Returns the current list of time intensity flags gathered by the program

    Args:
        None
    Returns:
        list (str): The current list of time intensity flags gathered by the program
    """

    return timing_list


def get_timeout_list() -> list[str]:

    """Returns the current list of scan timeout values gathered by the program

    Args:
        None
    Returns:
        list (str): The current list of scan timeout values gathered by the program
    """

    return timeout_list


def in_scan_types(item: str) -> bool:

    """Checks to see if the item is a valid scan flag

    Args:
        item (str): The item to be checked
    Returns:
        (bool): If the item is a valid scan flag
    """

    item = str(item)

    return item in scan_types


def in_ip_list(item: str) -> bool:

    """Checks to see if the item is in the current list of gathered IP addresses

    Args:
        item (str): The item to be checked
    Returns:
        (bool): If the item is in the list of gathered IP addresses
    """

    item = str(item)

    return item in ip_list


def in_port_list(item: str) -> bool:

    """Checks to see if the item is in the list of gathered ports

    Args:
        item (str): The item to be checked
    Returns:
        (bool): If the item is in the list of gathered ports
    """

    item = str(item)

    return item in port_list


def in_scan_list(item: str) -> bool:

    """Checks to see if the item is in the list of gathered scan flags

    Args:
        item (str): The item to be checked
    Returns:
        (bool): If the item is in the list of gathered scan flags
    """

    item = str(item)

    return item in scan_list


def in_timing_list(item: str) -> bool:

    """Checks to see if the item is in the list of gathered time intensity flags

    Args:
        item (str): The item to be checked
    Returns:
        (bool): If the item is in the list of gathered time intensity flags
    """

    item = str(item)

    return item in timing_list


def in_timeout_list(item: str) -> bool:

    """Checks to see if the item is in the list of gathered timeout values

    Args:
        item (str): The item to be checked
    Returns:
        (bool): If the item is in the list of gathered timeout values
    """

    item = str(item)

    return item in timeout_list


def port_checker(port: str) -> bool:

    """Checks to see if the submitted value is a valid port number

    Args:
        port (str): The number to be checked
    Returns:
        (bool): If the item is a valid port number
    """

    if re.findall(r"-", port):
        split_port: list[str] = []
        part_one: list[str] = []
        part_two: list[str] = []
        split_port += list(port)
        if split_port[0] != "-":
            switch = 0
            for item in split_port:
                if item == "-":
                    switch = 1
                if item != "-" and switch == 0:
                    part_one.append(item)
                elif item != "-" and switch == 1:
                    part_two.append(item)
            part_one = "".join(part_one)
            part_two = "".join(part_two)
            if (int(part_one) >= 0 and int(part_one) <= 65535) and (int(part_two) >= 0 and int(part_two) <= 65535) and int(part_one) < int(part_two):
                return True
    elif int(port) >= 0 and int(port) <= 65535:
        return True

    return False


def ip_checker(ip: str) -> bool:

    """Checks to see if the submitted value is a valid IP address

    Args:
        ip (str): The value to be checked
    Returns:
        (bool): If the item is a valid IP address
    """

    split_ip: list[str] = []
    split_octect: list[str] = []
    split_ip += ip.split(".")

    if len(split_ip) == 4:
        if re.findall(r"-", split_ip[3]):
            split_octect += split_ip[3].split("-")
            for item in split_octect:
                if item != "-" and (255 < int(item) or int(item) < 0):
                    return False
            return True
        elif re.findall(r"/", split_ip[3]):
            split_octect += split_ip[3].split("/")
            for item in split_octect:
                if item != "/" and (255 < int(item) or int(item) < 0):
                    return False
            return True
        for octet in split_ip:
            if 255 < int(octet) or int(octet) < 0:
                return False
    
        return True
    
    return False


def domain_checker(domain: str) -> bool:

    """Checks to see if the submitted value is a valid domain

    Args:
        domain (str): The value to be checked
    Returns:
        (bool): If the item is a valid domain
    """

    split_domain: list[str] = []
    split_domain += domain.split(".")

    if len(split_domain) in [2,3,4]:
        return True
    
    return False


def timeout_checker(timeout: str) -> int:

    """Checks to see if the submitted value is a valid timeout value

    Args:
        timeout (str): The value to be checked
    Returns:
        (bool): If the item is a valid timeout value
    """

    timeout: int = timeout.strip("t:")
    timeout = int(timeout)

    if timeout > 0:
        return timeout
    
    return 0


def parse_file(filename: str) -> None:

    """Iterates through the file and gathers all relevant data points from it

    Args:
        filename (str): The name of the file to be parsed
    Returns:
        None
    """

    if check_file(filename):

        with open(filename, "r", encoding="utf-8") as f:
            
            while True:

                content: str = f.readline()
                if not content:
                    break
                content_list: list[str] = content.split(" ")
                content_list[len(content_list) - 1] = content_list[len(content_list) - 1].strip("\n")
                for item in content_list:
                    if in_scan_types(item):
                        scan_list.append(item)
                        master_list.append(item)
                    elif len(re.findall(r"t:\d+", item)) == 1:
                        timeout = timeout_checker(item)
                        if timeout != 0:
                            timeout_list.append(timeout)
                            master_list.append(timeout)
                    elif len(re.findall(r"-T[1-5]", item)) == 1:
                        timing_list.append(item)
                        master_list.append(item)
                    elif len(item) >= 7:
                        if ip_checker(item):
                            ip_list.append(item)
                            master_list.append(item)
                        elif len(re.findall(r"\d+-?\d+", item)) == 1 and not re.findall(r"\.", item):
                            if port_checker(item):
                                port_list.append(item)
                                master_list.append(item)
                        else:
                            if domain_checker(item):
                                ip_list.append(item)
                                master_list.append(item)
                    elif len(item) >= 1 and len(item) <= 6 and len(re.findall(r"\d+-?\d+", item)) == 1:
                        if port_checker(item):
                            port_list.append(item)
                            master_list.append(item)

        f.close()
