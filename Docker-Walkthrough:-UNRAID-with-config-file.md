We suggest you go through one of the platform-specific walkthroughs to get a grounding in how telly works before setting it up in UNRAID.

Download an example [UNRAID 1.1 template].

Place that file in `/tower/flash/config/plugins/dockerman/templates-user`

Download an [example config file].

Place that config file into the folder you configured as `/etc/telly`; the default location is `/mnt/user/appdata/telly/`.

Edit the config as required; see one of the platform-specific walkthroughs for details.

Add a new docker using the template you just installed.

[[/images/unraid/unraid-settings-11.png|UNRAID config screen]]

Click Save and Done and telly should be available at http://YOUR_UNRAID_IP:6077.

You should now be able to move on to [add telly to Plex](https://github.com/tellytv/telly/wiki/Adding-Telly-to-Plex).

[UNRAID 1.1 template]: https://github.com/tellytv/telly/wiki/files/examples/unraid/Telly-11-ffmpeg.xml
[UNRAID 1.1a template]: https://github.com/tellytv/telly/wiki/files/examples/unraid/Telly-11.xml
[UNRAID 1.5 template]: https://github.com/tellytv/telly/wiki/files/examples/unraid/Telly-15.xml
[example config file]: https://github.com/tellytv/telly/wiki/files/examples/telly.config.toml
