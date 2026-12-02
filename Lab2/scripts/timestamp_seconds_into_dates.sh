#!/usr/bin/bash

SECONDS=( 1758495226 
	  1758585623
	  1758586202
	  1758586801
	  1758587401
	  1758588001
	  1758588601
	  1758589201
	)

for i in {0..7}; do
	echo "seconds: ${SECONDS[$i]} | date/time: $(date -d @${SECONDS[$i]})";
done
