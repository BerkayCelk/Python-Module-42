#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_ancient_text.py                                  :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli <berkceli@student.42istanbul.com.tr+#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/05/09 23:36:45 by berkceli           #+#    #+#             #
#   Updated: 2026/05/11 22:32:53 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

import sys
import typing

def read_files() -> None:
    
    argv_name = sys.argv[1]
    print(f"Accessing file '{sys.argv[1]}'")
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
    try:
        print("=== Cyber Archives Recovery ===")
        log_file: typing.IO = open(argv_name, "r")
        print("---\n")
        rd = log_file.read()
        print(f"{rd}")
        print("---")
        print(f"File 'ancient_fragment.txt' closed.")
        log_file.close()
        
    except (FileNotFoundError, PermissionError) as e:
        print(f"Error opening file {argv_name}: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
            
    
        
if __name__ == "__main__":
    read_files()

    
    
    
    