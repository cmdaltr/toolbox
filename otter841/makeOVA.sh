#!/bin/bash
VMX_FILE=$1
OVA_FILE=$2

clear
sleep 1

if [ -f "$VMX_FILE" ]; then
    if [ ! -f "$OVA_FILE" ]; then
        /Applications/VMware\ Fusion.app/Contents/Library/VMware\ OVF\ Tool/./ovftool --acceptAllEulas $VMX_FILE #$OVA_FILE
    else
        echo "$OVA_FILE already exists."
    fi
else
    echo "$VMX_FILE does not exist."
fi

