sa-lamp-metrics
===============

[![Build Status](https://github.com/softasap/sa-lamp-metrics/workflows/CI/badge.svg?event=push)](https://github.com/softasap/sa-lamp-metrics/actions?query=workflow%3ACI)

Installs PHP code-metrics / code-quality tools as standalone PHARs, plus the
`php-cli` interpreter they need to run (distro-tracked).

- phpcs (+ phpcbf) — PHP_CodeSniffer, the coding-standard linter and its auto-fixer

- phpmd — PHP Mess Detector

- phploc — PHP Lines Of Code (DISCONTINUED upstream, off by default — see below)

- phpdox — documentation generator (REMOVED: upstream unmaintained — see below)

Requirements
------------

An `apt`-based distribution (Ubuntu/Debian). The role installs `php-cli` from
the distro repositories as a prerequisite and downloads the tools as pinned
PHAR releases from their upstream GitHub releases.

Role Variables
--------------

| Variable          | Default | Notes                                                    |
|-------------------|---------|----------------------------------------------------------|
| `option_phpcs`    | `true`  | Install phpcs + phpcbf (PHPCSStandards/PHP_CodeSniffer)  |
| `option_phpmd`    | `true`  | Install phpmd (phpmd/phpmd)                              |
| `option_phploc`   | `false` | Install phploc — DISCONTINUED upstream, off by default   |
| `phpcs_version`   | `4.0.4` | Pinned phpcs release (also used for phpcbf)             |
| `phpcbf_version`  | `4.0.4` | Pinned phpcbf release                                    |
| `phpmd_version`   | `3.0.0` | Pinned phpmd release (requires PHP >= 8.1)              |

Example Playbook
----------------

```yaml
- hosts: all
  roles:
    - role: sa-lamp-metrics
```

To opt back in to the discontinued phploc tool:

```yaml
- hosts: all
  roles:
    - role: sa-lamp-metrics
      vars:
        option_phploc: true
```

Discontinued / removed tools
----------------------------

- **phploc** — `sebastianbergmann/phploc` was **archived upstream (Dec 2020)**;
  the PHAR is frozen at the final release `7.0.2` and is no longer maintained.
  It is kept installable for legacy users but is **off by default**
  (`option_phploc: false`). The rolling `https://phar.phpunit.de/phploc.phar`
  URL still serves the frozen release.

- **phpdox** — the documentation generator was **removed from this role**
  during the 2026 boilerplate port. Upstream (`theseer/phpdox`) is
  **unmaintained**: no release since `0.12.0` (2016) and its
  `http://phpdox.de/releases/phpdox.phar` download path is dead. Use an
  actively maintained alternative (e.g. phpDocumentor) if documentation
  generation is needed.

License
-------

MIT

Author
------

Vyacheslav Voronenko (http://www.voronenko.info/)

## Migration notes

### From 1.2.0

- `option_phpdox` — removed. phpdox upstream is unmaintained and its download path is dead; there is nothing to replace.
