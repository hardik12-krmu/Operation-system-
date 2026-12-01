
#!/bin/bash

echo "================================"
echo "       OSim Log Summary"
echo "================================"

LOG_FILE="outputs/osim.log"

if [ ! -f "$LOG_FILE" ]; then
    echo "No activity log found."
    exit 0
fi

echo "Total Activities:"
wc -l < "$LOG_FILE"

echo ""
echo "Recent Activities:"
tail -n 10 "$LOG_FILE"

echo ""
echo "Log Summary Completed!"
