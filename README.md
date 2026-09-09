# World

This repository is the shared public Proteus world-model knowledge base used
by both Proteus and Slipstream. The model sources and related assets live in
`public/`; `public/foundation.pr` defines the shared types, and
`public/PublicKB.pr` contains the top-level `%W` world model.

## Checkout layout

Keep the repositories as siblings:

```text
devl/
├── Proteus/
├── Slipstream/
└── World/
    └── public/
```

Then create the local resource links from each consumer repository:

```sh
cd /path/to/devl/Proteus
ln -s ../../World/public Resources/public

cd /path/to/devl/Slipstream
ln -s ../../World/public Resources/public
```

The links are intentionally ignored by the consumer repositories. Verify a
checkout before building with:

```sh
test -f Resources/public/foundation.pr
```
