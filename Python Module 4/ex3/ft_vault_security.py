#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_vault_security.py                                :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli <berkceli@student.42istanbul.com.tr+#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/05/12 10:24:41 by berkceli           #+#    #+#             #
#   Updated: 2026/05/12 18:45:46 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

def secure_archive() -> tuple[bool, str]:
    print("=== Cyber Archives Security ===")
    try:
        with open("ft_ancient_fragment.txt", "r") as text:
            arc: str = text.read()
            print(arc)

        with open("new_arch.txt", "w") as new:
            new.write(arc)

        return (True, "'Content successfully written to file'")

    except FileNotFoundError:
        return (False, "Hata: Kaynak dosya"
                "'ft_ancient_fragment.txt' bulunamadı.")
    except Exception as e:
        return (False, f"Beklenmedik bir güvenlik ihlali: {e}")


if __name__ == "__main__":
    result = secure_archive()
    print(result)
