CC = gcc
CFLAGS = -O2 -Wall -pthread -fopenmp
SRC_DIR = src
BIN_DIR = bin

# Source files
SRC = $(SRC_DIR)/main.c \
      $(SRC_DIR)/serial_sort.c \
      $(SRC_DIR)/pthread_sort.c \
      $(SRC_DIR)/openmp_sort.c \
    #   $(SRC_DIR)/quick_sort.c

# Output binary
BIN = $(BIN_DIR)/parallel_sort

.PHONY: all clean bench gui

all: $(BIN)

$(BIN_DIR):
	mkdir -p $(BIN_DIR)

$(BIN): $(SRC) | $(BIN_DIR)
	$(CC) $(CFLAGS) -o $@ $(SRC)

bench:
	bash bench/bench.sh

gui:
	python3 gui/gui.py

clean:
	rm -rf $(BIN)
