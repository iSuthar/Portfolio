.PHONY: help dashboard

help:
	@echo "Targets:"
	@echo "  dashboard   - regenerate dashboard.html from the folder + git history"

dashboard:
	@python3 tools/dashboard/build.py
