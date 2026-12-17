#!/bin/bash
# usage: get.sh outdir name 474url
out=$1; name=$2; u=$3; p=${u#https://i.pinimg.com/474x/}; p=${p%.jpg}
for ext in png jpg; do
  curl -sfL -o "$out/$name.$ext" "https://i.pinimg.com/originals/$p.$ext" && file -b --mime-type "$out/$name.$ext" | grep -q image && { echo "$name.$ext"; exit 0; }
  rm -f "$out/$name.$ext"
done
curl -sfL -o "$out/$name.jpg" "https://i.pinimg.com/736x/$p.jpg" && echo "$name.jpg (736)"
