#!/bin/bash

curl -L https://github.com/ggml-org/llama.cpp/releases/download/b7410/llama-b7410-bin-ubuntu-x64.tar.gz -o ./lib/llama-b7410-bin-ubuntu-x64.tar.gz
tar -xzvf ./lib/llama-b7410-bin-ubuntu-x64.tar.gz -C ./lib/
rm ./lib/llama-b7410-bin-ubuntu-x64.tar.gz