WORK IN PROGRESS COLLECTING MY BUILD NOTES

```
git clone https://github.com/tellytv/telly -b database-and-api
cd telly
git submodule init &&  git submodule update
cd frontend
npm install
sudo npm install -g @angular/cli
npm run build


➜  frontend git:(05a69f4) ✗ npm run build

> telly-fe@0.0.0 build /home/plex/dev/go-projects/telly/frontend
> ng build --prod --build-optimizer --base-href /manage/ --output-hashing none

Schema validation failed with the following errors:
  Data path ".builders['app-shell']" should have required property 'class'.
Error: Schema validation failed with the following errors:
  Data path ".builders['app-shell']" should have required property 'class'.
    at MergeMapSubscriber._registry.compile.pipe.operators_1.concatMap.validatorResult [as project] (/home/plex/dev/go-projects/telly/frontend/node_modules/@angular-devkit/core/src/workspace/workspace.js:198:42)
    at MergeMapSubscriber._tryNext (/home/plex/dev/go-projects/telly/frontend/node_modules/rxjs/internal/operators/mergeMap.js:65:27)
    at MergeMapSubscriber._next (/home/plex/dev/go-projects/telly/frontend/node_modules/rxjs/internal/operators/mergeMap.js:55:18)
    at MergeMapSubscriber.Subscriber.next (/home/plex/dev/go-projects/telly/frontend/node_modules/rxjs/internal/Subscriber.js:64:18)
    at MergeMapSubscriber.notifyNext (/home/plex/dev/go-projects/telly/frontend/node_modules/rxjs/internal/operators/mergeMap.js:84:26)
    at InnerSubscriber._next (/home/plex/dev/go-projects/telly/frontend/node_modules/rxjs/internal/InnerSubscriber.js:25:21)
    at InnerSubscriber.Subscriber.next (/home/plex/dev/go-projects/telly/frontend/node_modules/rxjs/internal/Subscriber.js:64:18)
    at MapSubscriber._next (/home/plex/dev/go-projects/telly/frontend/node_modules/rxjs/internal/operators/map.js:52:26)
    at MapSubscriber.Subscriber.next (/home/plex/dev/go-projects/telly/frontend/node_modules/rxjs/internal/Subscriber.js:64:18)
    at SwitchMapSubscriber.notifyNext (/home/plex/dev/go-projects/telly/frontend/node_modules/rxjs/internal/operators/switchMap.js:77:26)
npm ERR! code ELIFECYCLE
npm ERR! errno 1
npm ERR! telly-fe@0.0.0 build: `ng build --prod --build-optimizer --base-href /manage/ --output-hashing none`
npm ERR! Exit status 1
npm ERR!
npm ERR! Failed at the telly-fe@0.0.0 build script.
npm ERR! This is probably not a problem with npm. There is likely additional logging output above.

npm ERR! A complete log of this run can be found in:
npm ERR!     /home/plex/.npm/_logs/2019-06-30T19_06_50_214Z-debug.log
```