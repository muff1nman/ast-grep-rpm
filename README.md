# ast-grep-rpm

RPM packaging for [ast-grep](https://github.com/ast-grep/ast-grep), published
to the COPR project [`muff1nman/ast-grep`](https://copr.fedorainfracloud.org/coprs/muff1nman/ast-grep/).

The spec repackages upstream's prebuilt release binaries (x86_64, aarch64).
Upstream's `sg` alias is left out because it conflicts with `/usr/bin/sg`
from shadow-utils; use `ast-grep`.

## Updating

Bump `Version:` (and reset `Release:` to 1) in `ast-grep.spec`, add a
`%changelog` entry, push, then rebuild in COPR.

## Building locally

```sh
podman run --rm -v "$PWD:/spec:ro,Z" registry.fedoraproject.org/fedora:45 bash -c '
  dnf -y install rpm-build rpmdevtools unzip &&
  cp /spec/ast-grep.spec ~ && cd ~ && spectool -g -C ~ ast-grep.spec &&
  rpmbuild -ba --define "_sourcedir $HOME" ast-grep.spec'
```
