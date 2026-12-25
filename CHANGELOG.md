### 1.13.1: 2026-12-25

* Show where access goes on login page
* Block other sites from framing login page
* Hide server paths from error replies

### 1.13.0: 2026-12-15

* Add last logged day to recent foods

### 1.12.0: 2026-11-22

* Add compact detail level to get_food_log

### 1.11.1: 2026-10-15

* Fix leaked upstream connections in proxy

### 1.11.0: 2026-10-02

* Page results larger than 20 000 tokens
* Add get_result_page to page, filter and narrow them

### 1.10.1: 2026-09-28

* Keep idle sessions for 24 hours

### 1.10.0: 2026-09-11

* get_food_details reports nutrients per serving, as edits take them
* Stored per-100 g rows kept as `nutrients_per_100g`
* Food details state the serving weight edits use

### 1.9.3: 2026-08-28

* Editing a custom food's nutrients no longer multiplies its diary entries

### 1.9.2: 2026-08-27

* Send the entry id when deleting, so a biometric is really removed
* Refuse to report success when Cronometer accepted the delete but kept the entry

### 1.9.1: 2026-08-27

* Deleting an entry synced from Apple Health no longer fails on its sample data

### 1.9.0: 2026-08-27

* Delete a biometric measurement, such as a broken scale's reading
* Delete logged exercise entries
* Deleting matches each entry type's own id, not just `servingId`

### 1.8.0: 2026-08-26

* Add a serving size to an existing custom food
* Log a food by the piece as well as by weight
* A new measure inherits the food's own measure type

### 1.7.0: 2026-08-24

* Log a food entry at a given time of day
* Auto meal group follows that time
* Accept `HH:MM` when editing an entry time

### 1.6.2: 2026-08-23

* Accept `energy_kj` and `salt_g` when editing a food

### 1.6.1: 2026-08-23

* Never drop a measure when editing a food
* Keep measure ids when a recipe is updated
* Refuse writes that would orphan diary entries
* Stop posting the server message feed back

### 1.6.0: 2026-08-23

* Edit custom foods and recipes in place
* List your own foods and recipes
* Find every diary entry for a food
* Merge nutrient edits instead of replacing
* Keep the portion count when ingredients change

### 1.5.0: 2026-08-23

* Create weight-based recipes by default
* Log recipe portions as grams in the mobile app
* Add `cooked_grams` for dishes that lost water
* Add `serving_type` to keep the old behaviour

### 1.4.3: 2026-08-23

* Take real grams for recipe portions of any size
* Sum recipe weight from ingredients, not Cronometer's figure
* Note that cooking loss is not accounted for

### 1.4.2: 2026-08-19

* Point recipe entries at the gram measure
* Fix recipe entries reading 100x wrong in the app
* Add a gram measure to recipes that lack one
* Show the diary's own number for dangling measures

### 1.4.1: 2026-08-19

* Log recipe portions in real grams
* Show real grams for recipe entries in the log
* Fix recipe nutrient scaling in the food log

### 1.4.0: 2026-08-19

* Create and update recipes from ingredients
* List recently logged foods with counts
* Show logging streaks
* Read the account profile
* Re-login only on auth errors, not every failure

### 1.3.0: 2026-08-18

* Return every nutrient eaten, not only tracked ones
* Flag each nutrient as tracked or not
* Add `include_untracked` to keep the old view
* Round summed amounts by significant figures

### 1.2.1: 2026-08-17

* Offer the icon in 48, 96 and 256 px, Ref: [SEP-973](https://github.com/modelcontextprotocol/modelcontextprotocol/issues/1040#issuecomment-3967699520)
* Report our own version in `initialize`

### 1.2.0: 2026-08-17

* Set nutrient targets and limits
* Turn tracking of a nutrient on or off
* Name and unit each target in `get_targets`

### 1.1.1: 2026-08-17

* Add step-by-step self-hosting instructions
* Say how each kind of entry is removed
* Hold ruff to the supported Python version

### 1.1.0: 2026-08-17

* Set any of the 94 nutrients on a custom food
* Leave a nutrient unset instead of writing zero
* Reject unknown nutrient names loudly
* Add `list_nutrients` and `retire_custom_food`
* Accept `energy_kj` and `salt_g` from food labels

### 1.0.4: 2026-08-17

* Name the resource in discovery metadata

### 1.0.3: 2026-08-17

* Advertise the icon in the initialize response

### 1.0.2: 2026-08-17

* Serve an icon-bearing page at the root

### 1.0.1: 2026-08-17

* Serve a Cronometer favicon and icon
* Simplify the sign-in page

### 1.0.0: 2026-08-17

* Read the diary with food names and all nutrients
* Add, change and delete food entries
* Add and change notes, measurements and exercise
* Add, change and delete fasts
* Create own foods, copy days, mark days done
* Serve over HTTP behind an OAuth 2.1 login
* Accept a fixed token for Claude Code
* Support two-factor logins via `CRONOMETER_TOTP_SECRET`
* Add installer, service files and nginx site
