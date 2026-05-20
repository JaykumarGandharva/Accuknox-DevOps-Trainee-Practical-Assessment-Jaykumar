#!/bin/bash

while true
do
    echo -e "HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\n\r\n$(fortune | cowsay)" | nc -l 4499
done
