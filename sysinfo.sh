#!/bin/bash

echo "================================"
echo "       OSim System Info"
echo "================================"

echo "Operating System:"
uname -s

echo ""
echo "System Architecture:"
uname -m

echo ""
echo "Current Date and Time:"
date

echo ""
echo "Disk Information:"
df -h .

echo ""
echo "System Information Completed!"
