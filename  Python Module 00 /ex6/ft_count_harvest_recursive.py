# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_count_harvest_recursive.py                       :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli <berkceli@student.42istanbul.com.tr+#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/04/24 13:35:43 by berkceli           #+#    #+#             #
#   Updated: 2026/04/24 14:20:00 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

def ft_count_harvest_recursive():
    dys = int(input("Days until harvest: "))

    def helper(current_day, dys):
        if (current_day == dys + 1):
            return (print("Harvest Time!"))
        print(f"Day {current_day}")
        current_day += 1
        helper(current_day, dys)
    helper(1, dys)
