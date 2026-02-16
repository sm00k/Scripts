#This script is designed to print a test sheet on inkjet printers to
#prevent drying out and monitor the print head's condition. It works
#with printers connected via USB.

#!/bin/bash

function printing() {
    ping_coutn=0
    
    if ! ping -c 1 -W 1 $1 >/dev/null; then
	wakeonlan $2;
	while ! ping -c 1 -W 1 $1 >/dev/null; do
	    sleep 3;
	    if [ $ping_count -ge 60 ]; then
		exit 0
	    else
		echo $ping_count >/dev/null
		((ping_count++))
	    fi
	done
    fi
 
    lp -d printer_name -o print-quality=5 -o media=a4 ~/TestPage.pdf
    date
    sleep 600
    echo $3 | net rpc shutdown -I $1 -U AD/Admin
    date
}

printing $(awk 'NR==1 {print $1}' ~/.addr) $(awk 'NR==1 {print $2}' ~/.addr) $(awk 'NR==1 {print $1}' ~/.key)
