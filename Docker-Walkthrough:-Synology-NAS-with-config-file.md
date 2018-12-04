First, you'll need to create a config file.

For this, go through the Docker walkthrough for your computer [Mac/Linux/Windows].  When you're finished with that you will have the config file you need.  You can stop telly on your laptop by pressing cntl-c.

[Mac OS X Docker 1.1 walkthrough](https://github.com/tellytv/telly/wiki/Docker-Walkthrough%3A-Mac-OS-X-with-config-file)

[Linux Docker 1.1 walkthrough](https://github.com/tellytv/telly/wiki/Docker-Walkthrough%3A-Linux-with-config-file)

For Windows, you can use the standalone walkthrough, as the config file is the same with or without Docker.

[Windows standalone 1.1 walkthrough](https://github.com/tellytv/telly/wiki/Standalone-Walkthrough%3A-Windows-with-config-file)

Copy that config file into `docker/telly` on your Synology.

Now, to set up the container:

From the main menu, open Docker:

[[/images/synology/main-menu-crop.png|synology-main-menu]]


Search the registry for "telly".  The official image is `tellytv/telly`.  Double-click it to download the image to your NAS.

[[/images/synology/registry.png|synology-01]]


You'll be asked for a tag; select `dev-ffmpeg`.

[[/images/synology/registry-tag-crop.png|synology-01]]


When it has downloaded, find the image in the "Images" section.

[[/images/synology/images-crop.png|synology-01]]


Double-click to create a docker container:

[[/images/synology/create-container.png|synology-01]]


On the General Settings tab, enter a name and check "Enable Auto-restart"

[[/images/synology/settings-01-general.png|synology-01]]

On the Volume tab, click "Add Folder" and map `docker/telly` to `/etc/telly/` as shown below.

[[/images/synology/settings-02-volume.png|synology-01]]


On the Ports tab, click "+" and configure as shown below.

[[/images/synology/settings-03-ports.png|synology-01]]

There are no changes needed on the Links or Environment tabs.

Click Apply.

TODO: how to verify it is running?

You should now be able to move on to [add telly to Plex](https://github.com/tellytv/telly/wiki/Adding-Telly-to-Plex).