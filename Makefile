# GNU Make is the public entry point. Build tasks never publish or tag.
ifeq ($(OS),Windows_NT)
SHELL := cmd.exe
PYTHON ?= py -3.12
else
PYTHON ?= python3
endif

export GAME
.DEFAULT_GOAL := help
TASKS := help setup run test lint check build package verify release clean
.PHONY: $(TASKS)
.NOTPARALLEL:
$(TASKS):
	@$(PYTHON) -B tools/task.py $@
