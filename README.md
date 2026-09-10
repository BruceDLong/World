# World

This repository is the shared public Proteus world-model knowledge base used
by both Proteus and Slipstream. The model sources and related assets live in
`public/`; `public/KernelKB.pr` supplies the protected bootstrap knowledge, and
`public/PublicKB.pr` contains the top-level `%W` world model.
Collection-local prerequisite definitions may still use the `Foundation.pr`
name, as in `public/Informatics/Foundation.pr`.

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
test -f Resources/public/KernelKB.pr
```
