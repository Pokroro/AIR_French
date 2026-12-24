SEEN_PATH     := seens
OLD_PATH      := _old
g00_PATH      := g00
PATCH_PATH    := patch_files
GAME_PATH     := ..

.PHONY: default
default:
	# Create backups
	@if [ -f $(OLD_PATH)/Seen.txt ]; then \
		echo "Backups already in $(OLD_PATH)/, keeping them"; \
	else \
		mkdir -p $(OLD_PATH)/$(g00_PATH) && \
		cp $(GAME_PATH)/$(g00_PATH)/* $(OLD_PATH)/$(g00_PATH)/ && \
		cp $(GAME_PATH)/Gameexe.ini $(OLD_PATH)/ && \
		cp $(GAME_PATH)/Seen.txt $(OLD_PATH)/ && \
		chmod -R +rw $(OLD_PATH)/; \
	fi

	# Decompile original scenes archive (from the backup)
	@mkdir -p $(OLD_PATH)/$(SEEN_PATH)
	@kprl -d $(OLD_PATH)/Seen.txt -o $(OLD_PATH)/$(SEEN_PATH) -e utf-8
	
	# Add headers to .org files to enable translator's note, Western encoding, and lineation
	@mkdir -p $(SEEN_PATH)
	@cp $(OLD_PATH)/$(SEEN_PATH)/*.org $(SEEN_PATH)/
	@chmod -R +rw $(SEEN_PATH)/
	@for f in $(SEEN_PATH)/*.org; do \
		sed -i '1a\
\
#define __EnableGlosses__\
#load '\''rlBabel'\''' "$$f"; \
	done

	# Use full translation script to generate new .utf files
	@python finalize.py $(SEEN_PATH) $(OLD_PATH)/$(SEEN_PATH)
	
	# Compile translated scenes
	@cd $(SEEN_PATH) && \
	for f in *.org; do \
		file_short=$$(basename "$$f" .org); \
		echo "Compiling to $$file_short.TXT"; \
		rlc -o "$$file_short" -x Western -e utf-8 -d . -i ../Gameexe.ini "$$f" || exit 1; \
	done
	
	# Merge compiled scenes into a single script
	@kprl -a Seen.txt $(SEEN_PATH)/*.TXT
		
	# Compile new images
	@vaconv $(g00_PATH)/*.png -d $(g00_PATH)/
	
	# Apply patch
	@cp Seen.txt $(GAME_PATH)/Seen.txt
	@cp $(g00_PATH)/*.g00 $(GAME_PATH)/$(g00_PATH)/
	@cp 1.2.9.5.map $(GAME_PATH)/1.2.9.5.map
	@cp Gameexe.ini $(GAME_PATH)/Gameexe.ini
	@cp rlBabel.dll $(GAME_PATH)/rlBabel.dll
	@cp README.txt $(GAME_PATH)/README.txt
	
	@echo done

.PHONY: clean
clean:
	# Remove intermediate files
	@rm -f Seen.txt
	@rm -rf $(OLD_PATH)/$(SEEN_PATH)
	@rm -rf $(SEEN_PATH)
	@rm -f $(g00_PATH)/*.g00
	
	@echo done

.PHONY: revert
revert:
	# Use backup files to remove patch
	@cp $(OLD_PATH)/$(g00_PATH)/* $(GAME_PATH)/$(g00_PATH)/
	@cp $(OLD_PATH)/Seen.txt $(GAME_PATH)/Seen.txt
	@cp $(OLD_PATH)/Gameexe.ini $(GAME_PATH)/Gameexe.ini
	@rm -f $(GAME_PATH)/1.2.9.5.map
	@rm -f $(GAME_PATH)/rlBabel.dll
	@rm -f $(GAME_PATH)/README.txt

	# Delete backups
	@rm -rf $(OLD_PATH)/
	
	@echo done