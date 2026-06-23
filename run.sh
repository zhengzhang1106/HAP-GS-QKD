#!/bin/bash

PYTHON_SCRIPT="./SatQuMA_2.0.0-beta.py"

for (( i=0; i<=95; i+=5 ))
do
    echo "Launching: python $PYTHON_SCRIPT $i"
    nohup python "$PYTHON_SCRIPT" "$i" > "./logs/EU10min_$i.out" 2>&1 &
done