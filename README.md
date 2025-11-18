# oura-data-dump

#### Purpose
This is a quick personal project that pulls data from my Oura ring, so I can interpret my sleep, stress, etc.

pull-data.py is the main file which pulls the information and feeds it into a series of text files.

interpret-sleep.py calculates the times I was awake from that string of sleep categories, so I can compare it against my CPAP data to see if an internal or external factor awoke me.