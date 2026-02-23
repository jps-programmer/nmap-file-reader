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

extension_list: list[str] = ["txt", "doc", "docx", "odt"]

def string_type(item) -> bool:

    """Checks to see if the submitted value is a string type

    Args:
        item: The item to be checked
    Returns:
        (bool): If the item is a string
    """

    return type(item) == str

def name_long_enough(filename: str) -> bool:

    """Checks to see if the filename meets the minimum length possible for a valid filename

    Args:
        filename (str): The filename to be checked
    Returns:
        (bool): If the item is a valid filename
    """

    return len(filename) > 5

def has_right_extension(filename: str) -> bool:

    """Checks to see if the file has a valid extension type

    Args:
        filename (str): The filename to be checked
    Returns:
        (bool): If the item has a valid extension
    """

    return filename in extension_list

def check_file(filename: str) -> bool:

    """Checks to see if the submitted filename is valid for the program

    Args:
        filename (str): The filename to be checked
    Returns:
        (bool): If the item is a valid filename
    """

    if not string_type(filename):
        filename = str(filename)

    if name_long_enough(filename):

        file: list[str] = list(filename)
        i: int = len(file) - 1
        holder_string: str = ""

        while file[i] != "." and i > len(file) - 5:

            holder_string += file[i]
            i -= 1
        
        holder_string = holder_string[::-1]

        if has_right_extension(holder_string):
            return True
        else:
            return False
    else:
        return False
