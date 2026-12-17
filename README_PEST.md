Pest Management CRM -- Frappe
A Frappe Framework application for managing pest-control business
workflows, including customers, quotations, approvals, and work orders.
> \*\*Developer branch:\*\* `sharieff-development`\\
> \*\*Repository:\*\*
> https://github.com/pest19/bench/tree/sharieff-development\\
> \*\*Custom app name:\*\* `pest\_management`\\
> \*\*App source folder in this repository:\*\* `pest/`\\
> \*\*Framework target:\*\* Frappe `develop` branch (the development version
> used for this project)
---
1. Project overview
The application is intended to support the following business
operations:
Customer and contact management
Quotation creation and calculations
Tax and discount handling
Quotation approval workflow
Quotation print format and PDF generation
Emailing quotations
Work Order creation and service workflow
WhatsApp-related workflow/code (external API configuration may be
required)
The repository is a fork of the Frappe Bench repository and contains the
custom Pest Management app in the `pest/` subdirectory. Do not use the
repository root as the app path. The commands below point Bench to the
`pest/` folder.
2. Choose an installation method
Ubuntu/Linux: Follow Section
3.
Windows 10/11 with WSL 2: Follow Section
4.
Both methods install the development environment inside Linux. Do not
install MariaDB, Redis, Python packages, or Bench separately in Windows
when using WSL.
Version requirements used by current Frappe `develop` documentation
Component        Version target
---
Ubuntu           24.04 LTS or newer
Python           3.14
Node.js          24
MariaDB          11.8
Redis / Valkey   6 or newer
Yarn             1.22 or newer
pip              25.3 or newer
Git              Current Ubuntu package
These are the current Frappe `develop` documentation baselines, not a
guarantee that every future commit will retain them. Check the official
Frappe installation
guide if setup
is performed later or if a dependency check reports a mismatch.
3. Option A: Install on Ubuntu/Linux
3.1 Recommended system
Use Ubuntu 24.04 LTS or newer, with a stable internet connection.
Open a terminal and update Ubuntu:
``` bash
sudo apt update \&\& sudo apt upgrade -y
```
Install system packages:
``` bash
sudo apt install -y git curl build-essential python3-dev python3-pip \\
  libmariadb-dev pkg-config redis-server xvfb libfontconfig
```
Install the MariaDB 11.8 repository and server (the Frappe `develop`
requirements currently specify MariaDB 11.8):
``` bash
curl -LsS https://r.mariadb.com/downloads/mariadb\_repo\_setup | sudo bash -s -- --mariadb-server-version="mariadb-11.8"
sudo apt update
sudo apt install -y mariadb-server mariadb-client
```
Start and enable MariaDB and Redis:
``` bash
sudo systemctl enable --now mariadb
sudo systemctl enable --now redis-server
```
Secure MariaDB if it was not configured during installation:
``` bash
sudo mariadb-secure-installation
```
Keep the MariaDB administrative credentials safe. You will need the
database root password when creating the Frappe site.
3.2 Install Node.js and Yarn
Install NVM:
``` bash
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.3/install.sh | bash
```
Close and reopen the terminal, or load NVM:
``` bash
source \~/.bashrc
```
Install Node.js 24 and Yarn:
``` bash
nvm install 24
npm install -g yarn
```
Verify:
``` bash
node -v
npm -v
yarn -v
```
3.3 Install Python using uv
Install uv:
``` bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```
Load the shell configuration:
``` bash
source \~/.bashrc
```
Install Python 3.14 (the current Frappe `develop` documentation
baseline):
``` bash
uv python install 3.14 --default
python --version
```
If the exact Frappe commit/branch used by the project requires a
different Python version, use the version specified by that Frappe
branch.
3.4 Install Frappe Bench CLI
``` bash
uv tool install frappe-bench
```
Verify:
``` bash
bench --version
```
3.5 Continue with the common setup
Go to Section 5.
---
4. Option B: Install on Windows using WSL 2
4.1 Install WSL 2 and Ubuntu
Open PowerShell as Administrator in Windows and run:
``` powershell
wsl --install -d Ubuntu-24.04
```
Restart Windows if prompted. Open Ubuntu from the Start menu and create
a Linux username and password.
Check WSL:
``` powershell
wsl --status
wsl -l -v
```
The Ubuntu distribution should use WSL version 2. If needed:
``` powershell
wsl --set-version Ubuntu-24.04 2
```
4.2 Install Linux dependencies inside Ubuntu
From this point onward, run commands in the Ubuntu/WSL terminal, not
PowerShell.
``` bash
sudo apt update \&\& sudo apt upgrade -y
sudo apt install -y git curl build-essential python3-dev python3-pip \\
  libmariadb-dev pkg-config redis-server xvfb libfontconfig
```
Install MariaDB 11.8:
``` bash
curl -LsS https://r.mariadb.com/downloads/mariadb\_repo\_setup | sudo bash -s -- --mariadb-server-version="mariadb-11.8"
sudo apt update
sudo apt install -y mariadb-server mariadb-client
```
Start MariaDB and Redis:
``` bash
sudo service mariadb start
sudo service redis-server start
```
Secure MariaDB if required:
``` bash
sudo mariadb-secure-installation
```
4.3 Install Node.js, Yarn, Python, and Bench
Run the same commands as the Ubuntu/Linux option, inside WSL:
``` bash
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.3/install.sh | bash
source \~/.bashrc
nvm install 24
npm install -g yarn
```
Install uv and Python:
``` bash
curl -LsSf https://astral.sh/uv/install.sh | sh
source \~/.bashrc
uv python install 3.14 --default
```
Install Bench:
``` bash
uv tool install frappe-bench
bench --version
```
WSL notes: - Keep the project files inside the Linux filesystem (for
example, `\~/frappe-project`), not under `/mnt/c/`, for better
performance. - Start MariaDB and Redis whenever you restart WSL, unless
your WSL setup starts services automatically. - Use the Ubuntu terminal
for all `bench`, `git`, `yarn`, and Python commands.
Continue with Section
5.
---
5. Common steps: Install the Pest Management app
These steps are the same for Ubuntu and WSL. Run them in the Linux
terminal.
5.1 Create a workspace and initialize a Frappe Bench
``` bash
mkdir -p \~/frappe-project
cd \~/frappe-project
bench init --frappe-branch develop frappe-bench
cd frappe-bench
```
This creates a new Bench environment and downloads the Frappe Framework
development branch.
> The app was developed against Frappe development code. For the closest
> match, use the same Frappe branch/commit as the developer environment.
> `develop` is a moving branch, so a future version may introduce
> compatibility changes.
5.2 Clone this repository and select the developer branch
Clone the repository outside the Bench folder:
``` bash
cd \~/frappe-project
git clone --branch sharieff-development https://github.com/pest19/bench.git pest-source
```
Check the custom app folder:
``` bash
ls \~/frappe-project/pest-source/pest
```
The `pest/` folder should be the Frappe app root and should contain app
packaging files such as `pyproject.toml` or `setup.py`, plus the
`pest\_management/` Python package.
5.3 Add the custom app to Bench
The GitHub repository is a larger repository and the custom Frappe app is inside its `pest/` subfolder. Do not run `bench get-app` against the repository URL because that would clone the repository root, not the app subfolder.
Link the app folder into the Bench `apps` directory:
``` bash
cd \~/frappe-project/frappe-bench
ln -s \~/frappe-project/pest-source/pest apps/pest\_management
```
Confirm that the linked folder contains the Frappe app files and the `pest\_management/` Python package:
``` bash
ls -la apps/pest\_management
```
Install the app's Python package and resolve Bench requirements:
``` bash
./env/bin/pip install -e apps/pest\_management
bench setup requirements
```
If the `pest/` folder does not contain the app's packaging file (`pyproject.toml` or `setup.py`) and the `pest\_management/` package, stop and check the repository folder structure before continuing.
5.4 Create a new site
``` bash
bench new-site pest.localhost
```
Enter: 1. MariaDB root password when prompted. 2. A new Frappe
Administrator password.
Save the Administrator password. It is required to log in to the
site.
5.5 Install the app on the site
``` bash
bench --site pest.localhost install-app pest\_management
```
Verify:
``` bash
bench --site pest.localhost list-apps
```
The list should include `frappe` and `pest\_management`.
5.6 Enable developer mode (optional)
Only needed if the mentor will inspect or modify DocTypes and other
developer assets:
``` bash
bench --site pest.localhost set-config developer\_mode 1
bench --site pest.localhost clear-cache
```
5.7 Migrate, build, and start
``` bash
bench --site pest.localhost migrate
bench build
bench --site pest.localhost clear-cache
bench start
```
Keep the terminal running.
Open the browser:
http://pest.localhost:8000
Log in with:
Username: `Administrator`
Password: The password created in Section 5.4
If the hostname does not resolve, try:
``` bash
bench --site pest.localhost add-to-hosts
```
You can also try `http://localhost:8000`.
---
6. Updating the app after new GitHub changes
The repository was cloned to `\~/frappe-project/pest-source`. To get your
latest changes:
``` bash
cd \~/frappe-project/pest-source
git switch sharieff-development
git pull origin sharieff-development
```
Then update the installed app:
``` bash
cd \~/frappe-project/frappe-bench
bench --site pest.localhost migrate
bench build
bench --site pest.localhost clear-cache
```
Stop the running `bench start` process with `Ctrl+C`, then start it
again:
``` bash
bench start
```
If the app's Python or JavaScript dependencies have changed, update the
app requirements as appropriate before migrating.
7. Useful Bench commands
Run these commands from `\~/frappe-project/frappe-bench`:
---
Purpose                             Command
---
Start development server            `bench start`
List installed apps                 `bench --site pest.localhost list-apps`
Run migrations                      `bench --site pest.localhost migrate`
Build assets                        `bench build`
Clear site cache                    `bench --site pest.localhost clear-cache`
Open Frappe console                 `bench --site pest.localhost console`
Check Bench status                  `bench doctor`
Create a site backup                `bench --site pest.localhost backup --with-files`
8. Share your sample data with your mentor (backup and restore)
A normal GitHub clone contains the application code, not the records stored in your local MariaDB database. If your mentor wants to see the same sample customers, quotations, work orders, survey records, and uploaded attachments, share a Frappe site backup as well as the GitHub code.
8.1 Create a backup on the developer computer
Run this from your existing Bench directory, using the exact site name of the site that contains your sample data:
``` bash
cd \~/frappe-project/frappe-bench
bench --site pest.localhost backup --with-files
```
If your actual site has a different name (for example, `pest.local`), replace `pest.localhost` with that name.
The backup files are saved under:
``` text
sites/pest.localhost/private/backups/
```
Share the three files that have the same backup timestamp:
`\*-database.sql.gz` -- database records and site data (customers, quotations, work orders, etc.).
`\*-files.tar` -- public uploaded files.
`\*-private-files.tar` -- private uploaded files.
The exact filenames include a timestamp and site identifier. Keep the three matching files together.
8.2 What your mentor must do before restoring
Set up a compatible Frappe Bench environment using Sections 3 or 4 and 5.
Make sure the custom app code is present in the Bench `apps/pest\_management` folder (Section 5.3). The app code is not included in the database backup.
Copy the three backup files to the mentor's computer, for example into `\~/frappe-project/backups/`.
Create the destination site using the mentor's own MariaDB credentials:
``` bash
   cd \~/frappe-project/frappe-bench
   bench new-site pest.localhost
   ```
Enter the mentor's local MariaDB root password and choose a temporary Administrator password when prompted. The restore below replaces the site's database with the backup and sets the Administrator password specified in the restore command.
8.3 Restore the backup on the mentor computer
Run the command below, replacing the filenames with the actual matching backup filenames:
``` bash
bench --site pest.localhost restore /path/to/database.sql.gz \\
  --with-public-files /path/to/files.tar \\
  --with-private-files /path/to/private-files.tar \\
  --admin-password 'Choose-A-New-Strong-Password'
```
Bench may ask for the mentor's local MariaDB root credentials. They should enter their own credentials, not yours. The `--admin-password` value sets the Administrator password for the restored site; choose a new password and share it securely with the mentor.
After the restore completes, run:
``` bash
bench --site pest.localhost migrate
bench build
bench --site pest.localhost clear-cache
bench start
```
Open `http://pest.localhost:8000` and log in with:
Username: `Administrator`
Password: The new password supplied with `--admin-password`.
8.4 Important notes
The mentor does not need your MariaDB root password or your original Administrator password.
The backup contains the database and uploaded files, but not the custom app's source code. The app code must already be present in the mentor's Bench before restoring.
Restoring replaces the destination site's database and files with the backup contents. Use a new/empty destination site and do not restore over a site containing data the mentor needs to keep.
Share backups privately. Do not commit database backups, customer information, private files, credentials, API keys, or other confidential data to a public GitHub repository. Obtain the client's permission or anonymize the records before sharing.
If the mentor only needs to test the app with an empty database, they can skip this entire section and follow the fresh installation steps in Section 5.
See the official Frappe restore documentation for supported restore options.
9. Troubleshooting
MariaDB is not running
Ubuntu:
``` bash
sudo systemctl start mariadb
```
WSL:
``` bash
sudo service mariadb start
```
Redis is not running
Ubuntu:
``` bash
sudo systemctl start redis-server
```
WSL:
``` bash
sudo service redis-server start
```
App is not listed
``` bash
cd \~/frappe-project/frappe-bench
bench --site pest.localhost list-apps
```
If `pest\_management` is missing, confirm that `bench get-app` completed
successfully, then run:
``` bash
bench --site pest.localhost install-app pest\_management
```
Changes are not appearing
``` bash
bench --site pest.localhost migrate
bench build
bench --site pest.localhost clear-cache
```
Restart `bench start` afterwards.
PDF generation does not work
Current Frappe versions use Chromium for PDF generation. From the Bench
directory, try:
``` bash
bench setup-chrome
```
Then retry PDF generation. Check the Frappe installation documentation
for any additional system libraries required by the installed Chromium
version.
Installation fails due to version mismatch
This project uses a Frappe development branch. Check the Python,
Node.js, MariaDB, and Frappe versions against the requirements of the
exact Frappe commit used by the project. Do not assume that a newer
`develop` branch will always be compatible with an older app checkout.
---
10. Download links and documentation
Ubuntu Desktop
Install WSL
Git
Visual Studio Code
(optional)
Node Version Manager (NVM)
Node.js (NVM is used in the
commands above)
uv -- Python
installer
Python
MariaDB
Redis
Frappe installation
guide
Frappe Apps
documentation
Frappe Bench
commands
Most prerequisites on Ubuntu/WSL are installed using `apt`, NVM, and uv
commands above; separate Windows installers are not needed for the WSL
route.
11. Repository and branch
Repository: https://github.com/pest19/bench
Developer branch:
https://github.com/pest19/bench/tree/sharieff-development
Custom app directory: `pest/`
Frappe app name: `pest\_management`
The `sharieff-development` branch contains the Pest Management CRM
development work.
12. Developer
Sharieff
For installation issues, first share the complete terminal error message
and the output of:
``` bash
bench --version
python --version
node --version
yarn --version
mariadb --version
```
