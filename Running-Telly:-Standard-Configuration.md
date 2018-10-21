The typical configuration is telly and Plex running on the same network, most often on the same machine.  This usually gives the best results.

This means that typically the config will look something like this:

```
  Base-Address = "192.168.1.55:6077"
  Listen-Address = "0.0.0.0:6077"
```

In plex, if required, you'll enter `http://192.168.1.55:6077` as the discovery address for the telly virtual tuner.