#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_stream_management.py                             :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli <berkceli@student.42istanbul.com.tr+#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/05/12 09:48:03 by berkceli           #+#    #+#             #
#   Updated: 2026/05/12 10:23:12 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


import sys
import typing

def read_files() -> None:
    
    sys.stdout.write("=== Cyber Archives Recovery & Preservation ===\n")
    sys.stdout.flush()
    argv_name = sys.argv[1]
    print(f"Accessing file '{sys.argv[1]}'")
    if len(sys.argv) != 2:
        sys.stderr.write(f"Usage: fv_ancient_text.py <file>\n")
        return
    try:
        print("=== Cyber Archives Recovery ===")
        log_file: typing.IO = open(argv_name, "r")
        print("---\n")
        rd = log_file.read()
        print(f"{rd}")
        print("---")
        print(f"File 'ancient_fragment.txt' closed.")
        log_file.close()
        repl = rd.replace("\n", "&\n")
        file_name = input("Enter new file name (or empty): ")
        write_file: typing.IO = open(f"{file_name}", "w")
        write_file.write(repl)
        write_file.close()
        
    except Exception as e:
        sys.stderr.write(f"[STDERR] Error opening file: {e}\n")
        sys.stdout.flush()    
if __name__ == "__main__":
    read_files()

