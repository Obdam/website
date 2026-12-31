.PHONY: help serve build check lighthouse article clean

help: ## Show all commands
	@awk -F ':.*## ' '/^[a-z]+:.*## / { printf "make %-12s %s\n", $$1, $$2 }' $(MAKEFILE_LIST)

serve: ## Run the site on http://localhost:1313, including drafts
	hugo server --buildDrafts --buildFuture

build: ## Build the site in the public folder
	hugo --gc --minify --panicOnWarning --cleanDestinationDir

check: build ## Build the site and look for mistakes
	python3 tests/check_site.py public

lighthouse: build ## Build the site and test it with Lighthouse
	npx @lhci/cli autorun

article: ## Start a new article: make article name=my_article
	@test -n "$(name)" || { echo "Give the article a name: make article name=my_article"; exit 1; }
	hugo new content articles/$(name)/index.md

clean: ## Remove everything that was generated
	rm -rf public .lighthouseci .hugo_build.lock
