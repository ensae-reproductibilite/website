#!/bin/bash
quarto render --profile dev
quarto render slides --output-dir ../_site/slides
quarto preview
