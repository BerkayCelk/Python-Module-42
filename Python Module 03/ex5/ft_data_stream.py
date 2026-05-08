#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_data_stream.py                                   :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli <berkceli@student.42istanbul.com.tr+#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/05/06 15:34:27 by berkceli           #+#    #+#             #
#   Updated: 2026/05/08 20:42:41 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

import random
import typing

def gen_event(names: list[str], actions: list[str]) -> typing.Generator:
	while True:
		rand_name = random.choice(names)
		rand_action = random.choice(actions)
		yield(rand_name, rand_action)


def create_lst(names: list[str], actions: list[str]) -> list[tuple[str,str]]:
	event = gen_event(names, actions)
	lst_evnt: list[tuple[str,str]] = []
	for i in range(10):
		lst_evnt.append(next(event))
	return lst_evnt
		
def remove_event(lst_crt: list[tuple[str, str]]) -> typing.Generator:
	while lst_crt:
		rand_evnt = random.randint(0, len(lst_crt) - 1)
		print(f"Got event from list: {lst_crt[rand_evnt]}\n")
		lst_crt.remove(lst_crt[rand_evnt])
		print(f"Remains in list: {lst_crt}\n")
		yield lst_crt
		

if __name__ == "__main__":
	players = ["alice", "bob", "charlie", "dylan"]
	actions = ["run", "eat", "sleep", "grab", "move", "climb", "swim", "release", "use"]
	event = gen_event(players, actions)
	for i in range(1000):
		print(f"Event {i}: Player {next(event)[0]} did action"
			  f"{next(event)[1]}.\n")
	lst_crt = create_lst(players, actions)
	print(f"Built list of 10 events: {lst_crt}\n")
	
	
	rm_event = remove_event(lst_crt)
	for t in range(10):
		next(rm_event)
		
