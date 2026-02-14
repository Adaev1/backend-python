#!/bin/bash

docker build -t comments-db .
docker run -d \
    --name comments-db \
    -p 5432:5432 \
    comments-db
