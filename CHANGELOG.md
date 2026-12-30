# Changelog

## [v1.2.4](https://github.com/geertmeersman/miwa/tree/v1.2.4) (2026-12-30)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v1.2.3...v1.2.4)

**Merged pull requests:**

- fix: cache addresses, align auth/models, and persist sync timestamps [\#258](https://github.com/geertmeersman/miwa/pull/258) ([geertmeersman](https://github.com/geertmeersman))

## [v1.2.3](https://github.com/geertmeersman/miwa/tree/v1.2.3) (2026-12-24)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v1.2.2...v1.2.3)

**Merged pull requests:**

- fix: adapt parser for mijnmiwa.be site change [\#257](https://github.com/geertmeersman/miwa/pull/257) ([geertmeersman](https://github.com/geertmeersman))

## [v1.2.2](https://github.com/geertmeersman/miwa/tree/v1.2.2) (2026-12-24)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v1.2.1...v1.2.2)

**Merged pull requests:**

- fix: handle None XSRF-TOKEN cookie to prevent TypeError on failed login [\#256](https://github.com/geertmeersman/miwa/pull/256) ([geertmeersman](https://github.com/geertmeersman))
- chore\(deps\): bump release-drafter/release-drafter from 7 to 8 [\#254](https://github.com/geertmeersman/miwa/pull/254) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v1.2.1](https://github.com/geertmeersman/miwa/tree/v1.2.1) (2026-12-21)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v1.2.0...v1.2.1)

**Merged pull requests:**

- fix: add async\_remove\_entry to clean up store when config entry is deleted [\#255](https://github.com/geertmeersman/miwa/pull/255) ([geertmeersman](https://github.com/geertmeersman))

## [v1.2.0](https://github.com/geertmeersman/miwa/tree/v1.2.0) (2026-12-10)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v1.1.2...v1.2.0)

**Merged pull requests:**

- feat: device hierarchy, container devices, store fallback and improvements [\#253](https://github.com/geertmeersman/miwa/pull/253) ([geertmeersman](https://github.com/geertmeersman))
- feat: add store for data persistence and fallback on connection errors [\#252](https://github.com/geertmeersman/miwa/pull/252) ([geertmeersman](https://github.com/geertmeersman))
- fix: set minimum HA version 2026.12.0 in manifest, remove VERSION file [\#251](https://github.com/geertmeersman/miwa/pull/251) ([geertmeersman](https://github.com/geertmeersman))

## [v1.1.2](https://github.com/geertmeersman/miwa/tree/v1.1.2) (2026-12-08)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v1.1.1...v1.1.2)

**Merged pull requests:**

- fix: replace deprecated UNDEFINED with Undefined from homeassistant.helpers.typing [\#250](https://github.com/geertmeersman/miwa/pull/250) ([geertmeersman](https://github.com/geertmeersman))
- ci: combine PR workflows into single pr.yml [\#249](https://github.com/geertmeersman/miwa/pull/249) ([geertmeersman](https://github.com/geertmeersman))
- chore: remove redundant DISCORD\_WEBHOOK from step-level env [\#248](https://github.com/geertmeersman/miwa/pull/248) ([geertmeersman](https://github.com/geertmeersman))
- fix: use env var for Discord webhook conditional [\#247](https://github.com/geertmeersman/miwa/pull/247) ([geertmeersman](https://github.com/geertmeersman))
- chore: remove Discord references from README [\#246](https://github.com/geertmeersman/miwa/pull/246) ([geertmeersman](https://github.com/geertmeersman))
- chore: skip Discord notification if webhook secret is not set [\#245](https://github.com/geertmeersman/miwa/pull/245) ([geertmeersman](https://github.com/geertmeersman))
- fix: add maintainer badges and full changelog link to release template [\#244](https://github.com/geertmeersman/miwa/pull/244) ([geertmeersman](https://github.com/geertmeersman))
- fix: get version from draft release instead of semver-action [\#243](https://github.com/geertmeersman/miwa/pull/243) ([geertmeersman](https://github.com/geertmeersman))

## [v1.1.1](https://github.com/geertmeersman/miwa/tree/v1.1.1) (2026-10-23)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v1.1.0...v1.1.1)

**Merged pull requests:**

- fix: let release-drafter determine version via semver-increment, remove semver-action [\#242](https://github.com/geertmeersman/miwa/pull/242) ([geertmeersman](https://github.com/geertmeersman))
- fix: add Release prefix to release name template [\#241](https://github.com/geertmeersman/miwa/pull/241) ([geertmeersman](https://github.com/geertmeersman))
- fix: migrate release-drafter to new format, remove deprecated version-resolver [\#240](https://github.com/geertmeersman/miwa/pull/240) ([geertmeersman](https://github.com/geertmeersman))
- fix: add semver-increment patch to Maintenance and Documentation categories [\#239](https://github.com/geertmeersman/miwa/pull/239) ([geertmeersman](https://github.com/geertmeersman))
- chore: only trigger release drafter on custom\_components changes [\#237](https://github.com/geertmeersman/miwa/pull/237) ([geertmeersman](https://github.com/geertmeersman))
- chore: update release drafter template, remove beta release and dev-current workflows [\#236](https://github.com/geertmeersman/miwa/pull/236) ([geertmeersman](https://github.com/geertmeersman))
- feat: add workflow to auto-label PRs without custom\_components changes as skip-changelog [\#235](https://github.com/geertmeersman/miwa/pull/235) ([geertmeersman](https://github.com/geertmeersman))
- docs: add downloads \(latest release\) badge to README [\#234](https://github.com/geertmeersman/miwa/pull/234) ([geertmeersman](https://github.com/geertmeersman))
- chore: add local brand assets [\#233](https://github.com/geertmeersman/miwa/pull/233) ([geertmeersman](https://github.com/geertmeersman))
- chore: add semver fallback for missing tags in release workflows [\#232](https://github.com/geertmeersman/miwa/pull/232) ([geertmeersman](https://github.com/geertmeersman))
- chore\(deps\): bump EndBug/add-and-commit from 10 to 11 [\#231](https://github.com/geertmeersman/miwa/pull/231) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump actions/stale from 10 to 11 [\#230](https://github.com/geertmeersman/miwa/pull/230) ([dependabot[bot]](https://github.com/apps/dependabot))
- refactor: update funding configuration, enhance bug report template, … [\#229](https://github.com/geertmeersman/miwa/pull/229) ([geertmeersman](https://github.com/geertmeersman))
- refactor: remove obsolete workflows and enhance permissions in validation jobs [\#228](https://github.com/geertmeersman/miwa/pull/228) ([geertmeersman](https://github.com/geertmeersman))
- refactor: streamline beta release workflow and enhance versioning pro… [\#227](https://github.com/geertmeersman/miwa/pull/227) ([geertmeersman](https://github.com/geertmeersman))
- refactor: restructure release drafter configuration for improved clarity and functionality [\#226](https://github.com/geertmeersman/miwa/pull/226) ([geertmeersman](https://github.com/geertmeersman))
- refactor: update comments in PR labeler script for clarity and consistency [\#225](https://github.com/geertmeersman/miwa/pull/225) ([geertmeersman](https://github.com/geertmeersman))
- refactor: add PR labeler workflow for SemVer label assignment and checks [\#224](https://github.com/geertmeersman/miwa/pull/224) ([geertmeersman](https://github.com/geertmeersman))

## [v1.1.0](https://github.com/geertmeersman/miwa/tree/v1.1.0) (2026-06-30)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v1.0.0...v1.1.0)

**Merged pull requests:**

- feat: Added a consolidated invoice summary and a latest-invoice view for easier at-a-glance tracking [\#223](https://github.com/geertmeersman/miwa/pull/223) ([geertmeersman](https://github.com/geertmeersman))
- chore\(deps\): bump actions/checkout from 6 to 7 [\#222](https://github.com/geertmeersman/miwa/pull/222) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump actions/dependency-review-action from 4 to 5 [\#221](https://github.com/geertmeersman/miwa/pull/221) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump actions/github-script from 8 to 9 [\#220](https://github.com/geertmeersman/miwa/pull/220) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump hugo19941994/delete-draft-releases from 2.0.0 to 3.0.0 [\#219](https://github.com/geertmeersman/miwa/pull/219) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump EndBug/add-and-commit from 9 to 10 [\#218](https://github.com/geertmeersman/miwa/pull/218) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump release-drafter/release-drafter from 6 to 7 [\#217](https://github.com/geertmeersman/miwa/pull/217) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump actions/upload-artifact from 6 to 7 [\#216](https://github.com/geertmeersman/miwa/pull/216) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump actions/upload-artifact from 5 to 6 [\#215](https://github.com/geertmeersman/miwa/pull/215) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump actions/checkout from 5 to 6 [\#214](https://github.com/geertmeersman/miwa/pull/214) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump actions/upload-artifact from 4 to 5 [\#213](https://github.com/geertmeersman/miwa/pull/213) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore: archived ruff-actions replaced [\#212](https://github.com/geertmeersman/miwa/pull/212) ([geertmeersman](https://github.com/geertmeersman))
- chore\(release\): improved release workflow [\#211](https://github.com/geertmeersman/miwa/pull/211) ([geertmeersman](https://github.com/geertmeersman))
- chore\(deps\): bump ruff from 0.14.0 to 0.14.1 [\#209](https://github.com/geertmeersman/miwa/pull/209) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump colorlog from 6.9.0 to 6.10.1 [\#208](https://github.com/geertmeersman/miwa/pull/208) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump github/codeql-action from 3 to 4 [\#206](https://github.com/geertmeersman/miwa/pull/206) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump ruff from 0.13.3 to 0.14.0 [\#205](https://github.com/geertmeersman/miwa/pull/205) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump ruff from 0.13.2 to 0.13.3 [\#204](https://github.com/geertmeersman/miwa/pull/204) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump ruff from 0.13.1 to 0.13.2 [\#203](https://github.com/geertmeersman/miwa/pull/203) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump ruff from 0.13.0 to 0.13.1 [\#202](https://github.com/geertmeersman/miwa/pull/202) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump ruff from 0.12.12 to 0.13.0 [\#201](https://github.com/geertmeersman/miwa/pull/201) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump actions/setup-python from 5 to 6 [\#200](https://github.com/geertmeersman/miwa/pull/200) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump actions/github-script from 7 to 8 [\#199](https://github.com/geertmeersman/miwa/pull/199) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump actions/stale from 9 to 10 [\#198](https://github.com/geertmeersman/miwa/pull/198) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump ruff from 0.12.10 to 0.12.12 [\#197](https://github.com/geertmeersman/miwa/pull/197) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump actions/checkout from 4 to 5 [\#196](https://github.com/geertmeersman/miwa/pull/196) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump ruff from 0.12.8 to 0.12.10 [\#195](https://github.com/geertmeersman/miwa/pull/195) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump ruff from 0.12.7 to 0.12.8 [\#194](https://github.com/geertmeersman/miwa/pull/194) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v1.0.0](https://github.com/geertmeersman/miwa/tree/v1.0.0) (2025-08-06)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.8.0...v1.0.0)

**Closed issues:**

- deprecated [\#172](https://github.com/geertmeersman/miwa/issues/172)

**Merged pull requests:**

- chore: Pass config\_entry explicitly to DataUpdateCoordinator to avoid C… [\#193](https://github.com/geertmeersman/miwa/pull/193) ([geertmeersman](https://github.com/geertmeersman))
- chore\(deps\): bump ruff from 0.12.5 to 0.12.7 [\#192](https://github.com/geertmeersman/miwa/pull/192) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): update pip requirement from \<25.2,\>=8.0.3 to \>=8.0.3,\<25.3 [\#191](https://github.com/geertmeersman/miwa/pull/191) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump hugo19941994/delete-draft-releases from 1.0.1 to 2.0.0 [\#190](https://github.com/geertmeersman/miwa/pull/190) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump ruff from 0.12.4 to 0.12.5 [\#189](https://github.com/geertmeersman/miwa/pull/189) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump ruff from 0.12.3 to 0.12.4 [\#188](https://github.com/geertmeersman/miwa/pull/188) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump ruff from 0.12.2 to 0.12.3 [\#187](https://github.com/geertmeersman/miwa/pull/187) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump ruff from 0.12.1 to 0.12.2 [\#186](https://github.com/geertmeersman/miwa/pull/186) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump ruff from 0.12.0 to 0.12.1 [\#185](https://github.com/geertmeersman/miwa/pull/185) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore\(deps\): bump ruff from 0.11.13 to 0.12.0 [\#184](https://github.com/geertmeersman/miwa/pull/184) ([dependabot[bot]](https://github.com/apps/dependabot))
- fix: reduce to 1 commit when releasing [\#183](https://github.com/geertmeersman/miwa/pull/183) ([geertmeersman](https://github.com/geertmeersman))
- fix: sync dev-current workflow trigger [\#182](https://github.com/geertmeersman/miwa/pull/182) ([geertmeersman](https://github.com/geertmeersman))
- chore\(deps\): bump ruff from 0.11.12 to 0.11.13 [\#181](https://github.com/geertmeersman/miwa/pull/181) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.11.5 to 0.11.12 [\#180](https://github.com/geertmeersman/miwa/pull/180) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): update pip requirement from \<25.1,\>=8.0.3 to \>=8.0.3,\<25.2 [\#174](https://github.com/geertmeersman/miwa/pull/174) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.11.4 to 0.11.5 [\#171](https://github.com/geertmeersman/miwa/pull/171) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v0.8.0](https://github.com/geertmeersman/miwa/tree/v0.8.0) (2025-04-08)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.7.0...v0.8.0)

**Merged pull requests:**

- fix: temporary bypass SSL certificate validation, until they fix it [\#170](https://github.com/geertmeersman/miwa/pull/170) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.9.9 to 0.11.4 [\#169](https://github.com/geertmeersman/miwa/pull/169) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.9.7 to 0.9.9 [\#165](https://github.com/geertmeersman/miwa/pull/165) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.9.3 to 0.9.7 [\#164](https://github.com/geertmeersman/miwa/pull/164) ([dependabot[bot]](https://github.com/apps/dependabot))
- docs: readme [\#160](https://github.com/geertmeersman/miwa/pull/160) ([geertmeersman](https://github.com/geertmeersman))

## [v0.7.0](https://github.com/geertmeersman/miwa/tree/v0.7.0) (2025-01-27)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.6.0...v0.7.0)

**Merged pull requests:**

- fix: credential check [\#159](https://github.com/geertmeersman/miwa/pull/159) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.8.6 to 0.9.3 [\#157](https://github.com/geertmeersman/miwa/pull/157) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): update pip requirement from \<24.4,\>=8.0.3 to \>=8.0.3,\<25.1 [\#156](https://github.com/geertmeersman/miwa/pull/156) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore: github sync dev-current workflow [\#153](https://github.com/geertmeersman/miwa/pull/153) ([geertmeersman](https://github.com/geertmeersman))
- chore: codespell [\#152](https://github.com/geertmeersman/miwa/pull/152) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.8.4 to 0.8.6 [\#151](https://github.com/geertmeersman/miwa/pull/151) ([dependabot[bot]](https://github.com/apps/dependabot))
- fix: pretty-format-json [\#150](https://github.com/geertmeersman/miwa/pull/150) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.8.3 to 0.8.4 [\#149](https://github.com/geertmeersman/miwa/pull/149) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.8.2 to 0.8.3 [\#148](https://github.com/geertmeersman/miwa/pull/148) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.8.0 to 0.8.2 [\#147](https://github.com/geertmeersman/miwa/pull/147) ([dependabot[bot]](https://github.com/apps/dependabot))
- fix: github workflow delete pre-releases on release [\#145](https://github.com/geertmeersman/miwa/pull/145) ([geertmeersman](https://github.com/geertmeersman))

## [v0.6.0](https://github.com/geertmeersman/miwa/tree/v0.6.0) (2024-11-28)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.5.3...v0.6.0)

**Merged pull requests:**

- fix: pass if no rights for payments view [\#144](https://github.com/geertmeersman/miwa/pull/144) ([geertmeersman](https://github.com/geertmeersman))
- fix: beta release zip file [\#143](https://github.com/geertmeersman/miwa/pull/143) ([geertmeersman](https://github.com/geertmeersman))
- fix: fetch\_data retuns False [\#142](https://github.com/geertmeersman/miwa/pull/142) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.7.4 to 0.8.0 [\#141](https://github.com/geertmeersman/miwa/pull/141) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.7.3 to 0.7.4 [\#140](https://github.com/geertmeersman/miwa/pull/140) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.7.2 to 0.7.3 [\#139](https://github.com/geertmeersman/miwa/pull/139) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore: zip\_release for hacs [\#138](https://github.com/geertmeersman/miwa/pull/138) ([geertmeersman](https://github.com/geertmeersman))
- docs: release template [\#137](https://github.com/geertmeersman/miwa/pull/137) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump colorlog from 6.8.2 to 6.9.0 [\#136](https://github.com/geertmeersman/miwa/pull/136) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.7.1 to 0.7.2 [\#135](https://github.com/geertmeersman/miwa/pull/135) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): update pip requirement from \<24.3,\>=8.0.3 to \>=8.0.3,\<24.4 [\#134](https://github.com/geertmeersman/miwa/pull/134) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.7.0 to 0.7.1 [\#133](https://github.com/geertmeersman/miwa/pull/133) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.6.9 to 0.7.0 [\#132](https://github.com/geertmeersman/miwa/pull/132) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.6.8 to 0.6.9 [\#131](https://github.com/geertmeersman/miwa/pull/131) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.6.7 to 0.6.8 [\#130](https://github.com/geertmeersman/miwa/pull/130) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.6.5 to 0.6.7 [\#129](https://github.com/geertmeersman/miwa/pull/129) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.6.4 to 0.6.5 [\#128](https://github.com/geertmeersman/miwa/pull/128) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.6.2 to 0.6.4 [\#127](https://github.com/geertmeersman/miwa/pull/127) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.5.1 to 0.6.2 [\#125](https://github.com/geertmeersman/miwa/pull/125) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): update pip requirement from \<24.2,\>=8.0.3 to \>=8.0.3,\<24.3 [\#120](https://github.com/geertmeersman/miwa/pull/120) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.5.0 to 0.5.1 [\#117](https://github.com/geertmeersman/miwa/pull/117) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.4.10 to 0.5.0 [\#116](https://github.com/geertmeersman/miwa/pull/116) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): update pip requirement from \<24.1,\>=8.0.3 to \>=8.0.3,\<24.2 [\#115](https://github.com/geertmeersman/miwa/pull/115) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.4.9 to 0.4.10 [\#114](https://github.com/geertmeersman/miwa/pull/114) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.4.8 to 0.4.9 [\#113](https://github.com/geertmeersman/miwa/pull/113) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.4.7 to 0.4.8 [\#112](https://github.com/geertmeersman/miwa/pull/112) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.4.5 to 0.4.7 [\#111](https://github.com/geertmeersman/miwa/pull/111) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.4.4 to 0.4.5 [\#110](https://github.com/geertmeersman/miwa/pull/110) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.4.3 to 0.4.4 [\#109](https://github.com/geertmeersman/miwa/pull/109) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.4.2 to 0.4.3 [\#108](https://github.com/geertmeersman/miwa/pull/108) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.4.1 to 0.4.2 [\#107](https://github.com/geertmeersman/miwa/pull/107) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.3.7 to 0.4.1 [\#106](https://github.com/geertmeersman/miwa/pull/106) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.3.4 to 0.3.7 [\#105](https://github.com/geertmeersman/miwa/pull/105) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.3.3 to 0.3.4 [\#103](https://github.com/geertmeersman/miwa/pull/103) ([dependabot[bot]](https://github.com/apps/dependabot))
- refactor: improve github workflows [\#102](https://github.com/geertmeersman/miwa/pull/102) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.3.2 to 0.3.3 [\#101](https://github.com/geertmeersman/miwa/pull/101) ([dependabot[bot]](https://github.com/apps/dependabot))
- docs: bug\_report markdown [\#100](https://github.com/geertmeersman/miwa/pull/100) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.3.0 to 0.3.2 [\#99](https://github.com/geertmeersman/miwa/pull/99) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.2.2 to 0.3.0 [\#98](https://github.com/geertmeersman/miwa/pull/98) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.2.1 to 0.2.2 [\#97](https://github.com/geertmeersman/miwa/pull/97) ([dependabot[bot]](https://github.com/apps/dependabot))
- refactor: lint [\#96](https://github.com/geertmeersman/miwa/pull/96) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.2.0 to 0.2.1 [\#95](https://github.com/geertmeersman/miwa/pull/95) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump release-drafter/release-drafter from 5 to 6 [\#94](https://github.com/geertmeersman/miwa/pull/94) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.1.14 to 0.2.0 [\#93](https://github.com/geertmeersman/miwa/pull/93) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): update pip requirement from \<23.4,\>=8.0.3 to \>=8.0.3,\<24.1 [\#92](https://github.com/geertmeersman/miwa/pull/92) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump colorlog from 6.8.0 to 6.8.2 [\#91](https://github.com/geertmeersman/miwa/pull/91) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump actions/dependency-review-action from 3 to 4 [\#90](https://github.com/geertmeersman/miwa/pull/90) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.1.13 to 0.1.14 [\#89](https://github.com/geertmeersman/miwa/pull/89) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.1.11 to 0.1.13 [\#88](https://github.com/geertmeersman/miwa/pull/88) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.1.9 to 0.1.11 [\#87](https://github.com/geertmeersman/miwa/pull/87) ([dependabot[bot]](https://github.com/apps/dependabot))
- fix: ignore workflows [\#86](https://github.com/geertmeersman/miwa/pull/86) ([geertmeersman](https://github.com/geertmeersman))
- fix: ignore workflows [\#85](https://github.com/geertmeersman/miwa/pull/85) ([geertmeersman](https://github.com/geertmeersman))
- fix: workflows ignore [\#84](https://github.com/geertmeersman/miwa/pull/84) ([geertmeersman](https://github.com/geertmeersman))
- fix: workflow dependency [\#83](https://github.com/geertmeersman/miwa/pull/83) ([geertmeersman](https://github.com/geertmeersman))
- fix: workflow dependency [\#82](https://github.com/geertmeersman/miwa/pull/82) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.1.8 to 0.1.9 [\#81](https://github.com/geertmeersman/miwa/pull/81) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v0.5.3](https://github.com/geertmeersman/miwa/tree/v0.5.3) (2023-12-21)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.5.2...v0.5.3)

**Closed issues:**

- Afvalkalender [\#75](https://github.com/geertmeersman/miwa/issues/75)

**Merged pull requests:**

- fix: jsonpath dependency [\#80](https://github.com/geertmeersman/miwa/pull/80) ([geertmeersman](https://github.com/geertmeersman))
- fix: remove requirements [\#79](https://github.com/geertmeersman/miwa/pull/79) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump github/codeql-action from 2 to 3 [\#78](https://github.com/geertmeersman/miwa/pull/78) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump actions/upload-artifact from 3 to 4 [\#77](https://github.com/geertmeersman/miwa/pull/77) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.1.7 to 0.1.8 [\#76](https://github.com/geertmeersman/miwa/pull/76) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump heinrichreimer/github-changelog-generator-action from 2.3 to 2.4 [\#74](https://github.com/geertmeersman/miwa/pull/74) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump actions/stale from 8 to 9 [\#73](https://github.com/geertmeersman/miwa/pull/73) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump actions/setup-python from 4.7.1 to 5.0.0 [\#72](https://github.com/geertmeersman/miwa/pull/72) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.1.6 to 0.1.7 [\#71](https://github.com/geertmeersman/miwa/pull/71) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump colorlog from 6.7.0 to 6.8.0 [\#70](https://github.com/geertmeersman/miwa/pull/70) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v0.5.2](https://github.com/geertmeersman/miwa/tree/v0.5.2) (2023-11-28)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.5.1...v0.5.2)

**Merged pull requests:**

- fix: filter out sensitive fields in debug [\#69](https://github.com/geertmeersman/miwa/pull/69) ([geertmeersman](https://github.com/geertmeersman))

## [v0.5.1](https://github.com/geertmeersman/miwa/tree/v0.5.1) (2023-11-28)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.5.0...v0.5.1)

**Merged pull requests:**

- fix: filter out password when debugging [\#68](https://github.com/geertmeersman/miwa/pull/68) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.1.5 to 0.1.6 [\#66](https://github.com/geertmeersman/miwa/pull/66) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump actions/upload-artifact from 2 to 3 [\#65](https://github.com/geertmeersman/miwa/pull/65) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump actions/github-script from 6 to 7 [\#64](https://github.com/geertmeersman/miwa/pull/64) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v0.5.0](https://github.com/geertmeersman/miwa/tree/v0.5.0) (2023-11-25)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.4.3...v0.5.0)

**Merged pull requests:**

- Dev current [\#67](https://github.com/geertmeersman/miwa/pull/67) ([geertmeersman](https://github.com/geertmeersman))
- fix: Release workflow - remove path from zip [\#63](https://github.com/geertmeersman/miwa/pull/63) ([geertmeersman](https://github.com/geertmeersman))
- fix: Release workflow - add zip artifact [\#62](https://github.com/geertmeersman/miwa/pull/62) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.1.4 to 0.1.5 [\#61](https://github.com/geertmeersman/miwa/pull/61) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.1.3 to 0.1.4 [\#60](https://github.com/geertmeersman/miwa/pull/60) ([dependabot[bot]](https://github.com/apps/dependabot))
- fix: Bump Python and HA [\#59](https://github.com/geertmeersman/miwa/pull/59) ([geertmeersman](https://github.com/geertmeersman))
- Bump ruff from 0.0.292 to 0.1.3 [\#58](https://github.com/geertmeersman/miwa/pull/58) ([dependabot[bot]](https://github.com/apps/dependabot))
- Update pip requirement from \<23.3,\>=8.0.3 to \>=8.0.3,\<23.4 [\#56](https://github.com/geertmeersman/miwa/pull/56) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v0.4.3](https://github.com/geertmeersman/miwa/tree/v0.4.3) (2023-10-14)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.4.2...v0.4.3)

**Closed issues:**

- Update miwa to support the changed way in which attributes are excluded from recording [\#51](https://github.com/geertmeersman/miwa/issues/51)

**Merged pull requests:**

- Bump ruff from 0.0.291 to 0.0.292 [\#55](https://github.com/geertmeersman/miwa/pull/55) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump actions/setup-python from 4.7.0 to 4.7.1 [\#54](https://github.com/geertmeersman/miwa/pull/54) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump ruff from 0.0.290 to 0.0.291 [\#53](https://github.com/geertmeersman/miwa/pull/53) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v0.4.2](https://github.com/geertmeersman/miwa/tree/v0.4.2) (2023-09-22)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.4.1...v0.4.2)

**Merged pull requests:**

- fix: Remove support for excluding attributes in recorder platforms. r… [\#52](https://github.com/geertmeersman/miwa/pull/52) ([geertmeersman](https://github.com/geertmeersman))
- Bump ruff from 0.0.287 to 0.0.290 [\#50](https://github.com/geertmeersman/miwa/pull/50) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump actions/checkout from 3 to 4 [\#49](https://github.com/geertmeersman/miwa/pull/49) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump ruff from 0.0.286 to 0.0.287 [\#48](https://github.com/geertmeersman/miwa/pull/48) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v0.4.1](https://github.com/geertmeersman/miwa/tree/v0.4.1) (2023-09-01)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.4.0...v0.4.1)

**Merged pull requests:**

- fix: ATTRS\_TO\_IGNORE\_RECORDER [\#47](https://github.com/geertmeersman/miwa/pull/47) ([geertmeersman](https://github.com/geertmeersman))
- Bump ruff from 0.0.285 to 0.0.286 [\#46](https://github.com/geertmeersman/miwa/pull/46) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v0.4.0](https://github.com/geertmeersman/miwa/tree/v0.4.0) (2023-08-27)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.3.0...v0.4.0)

**Merged pull requests:**

- docs: TOC & debug info [\#45](https://github.com/geertmeersman/miwa/pull/45) ([geertmeersman](https://github.com/geertmeersman))
- fix: api response changed  for invoices [\#44](https://github.com/geertmeersman/miwa/pull/44) ([geertmeersman](https://github.com/geertmeersman))
- Bump ruff from 0.0.278 to 0.0.285 [\#43](https://github.com/geertmeersman/miwa/pull/43) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump actions/setup-python from 4.6.1 to 4.7.0 [\#39](https://github.com/geertmeersman/miwa/pull/39) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump ruff from 0.0.277 to 0.0.278 [\#38](https://github.com/geertmeersman/miwa/pull/38) ([dependabot[bot]](https://github.com/apps/dependabot))
- Update pip requirement from \<23.2,\>=8.0.3 to \>=8.0.3,\<23.3 [\#37](https://github.com/geertmeersman/miwa/pull/37) ([dependabot[bot]](https://github.com/apps/dependabot))
- refactor: workflow renaming & integration into hacs default [\#36](https://github.com/geertmeersman/miwa/pull/36) ([geertmeersman](https://github.com/geertmeersman))

## [v0.3.0](https://github.com/geertmeersman/miwa/tree/v0.3.0) (2023-07-10)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.2.4...v0.3.0)

**Merged pull requests:**

- Create pt.json [\#35](https://github.com/geertmeersman/miwa/pull/35) ([ViPeR5000](https://github.com/ViPeR5000))
- Bump ruff from 0.0.275 to 0.0.277 [\#34](https://github.com/geertmeersman/miwa/pull/34) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump ruff from 0.0.272 to 0.0.275 [\#33](https://github.com/geertmeersman/miwa/pull/33) ([dependabot[bot]](https://github.com/apps/dependabot))
- Create FUNDING.yml [\#32](https://github.com/geertmeersman/miwa/pull/32) ([geertmeersman](https://github.com/geertmeersman))
- Bump wakatime/semver-action from 1.5.1 to 1.6.0 [\#31](https://github.com/geertmeersman/miwa/pull/31) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump ruff from 0.0.270 to 0.0.272 [\#30](https://github.com/geertmeersman/miwa/pull/30) ([dependabot[bot]](https://github.com/apps/dependabot))
- fix: beta release [\#29](https://github.com/geertmeersman/miwa/pull/29) ([geertmeersman](https://github.com/geertmeersman))

## [v0.2.4](https://github.com/geertmeersman/miwa/tree/v0.2.4) (2023-06-01)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.2.3...v0.2.4)

**Merged pull requests:**

- fix: Ignore attributes in HA recorder [\#28](https://github.com/geertmeersman/miwa/pull/28) ([geertmeersman](https://github.com/geertmeersman))
- Bump actions/setup-python from 4.6.0 to 4.6.1 [\#27](https://github.com/geertmeersman/miwa/pull/27) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump ruff from 0.0.269 to 0.0.270 [\#26](https://github.com/geertmeersman/miwa/pull/26) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v0.2.3](https://github.com/geertmeersman/miwa/tree/v0.2.3) (2023-05-23)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.2.2...v0.2.3)

**Closed issues:**

- Exception 'NoneType' object has no attribute 'get' [\#16](https://github.com/geertmeersman/miwa/issues/16)

**Merged pull requests:**

- Session fix [\#25](https://github.com/geertmeersman/miwa/pull/25) ([geertmeersman](https://github.com/geertmeersman))
- Merge pull request \#22 from geertmeersman/main [\#24](https://github.com/geertmeersman/miwa/pull/24) ([geertmeersman](https://github.com/geertmeersman))
- Ruff [\#23](https://github.com/geertmeersman/miwa/pull/23) ([geertmeersman](https://github.com/geertmeersman))
- Merge pull request \#21 from geertmeersman/dev-current [\#22](https://github.com/geertmeersman/miwa/pull/22) ([geertmeersman](https://github.com/geertmeersman))
- Extra attributes fix & laatste lediging sensor [\#21](https://github.com/geertmeersman/miwa/pull/21) ([geertmeersman](https://github.com/geertmeersman))

## [v0.2.2](https://github.com/geertmeersman/miwa/tree/v0.2.2) (2023-05-22)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.2.1...v0.2.2)

**Merged pull requests:**

- Restored auto corrected double line for division [\#20](https://github.com/geertmeersman/miwa/pull/20) ([geertmeersman](https://github.com/geertmeersman))

## [v0.2.1](https://github.com/geertmeersman/miwa/tree/v0.2.1) (2023-05-22)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.2.0...v0.2.1)

**Merged pull requests:**

- Extra attributes reduced output [\#19](https://github.com/geertmeersman/miwa/pull/19) ([geertmeersman](https://github.com/geertmeersman))

## [v0.2.0](https://github.com/geertmeersman/miwa/tree/v0.2.0) (2023-05-22)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.1.9...v0.2.0)

**Merged pull requests:**

- Refactoring scopes and limited sensors for emptyings, references \#16 [\#18](https://github.com/geertmeersman/miwa/pull/18) ([geertmeersman](https://github.com/geertmeersman))

## [v0.1.9](https://github.com/geertmeersman/miwa/tree/v0.1.9) (2023-05-22)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.1.8...v0.1.9)

**Merged pull requests:**

- Ondergrondse ledigingen, references \#16 [\#17](https://github.com/geertmeersman/miwa/pull/17) ([geertmeersman](https://github.com/geertmeersman))
- Bump ruff from 0.0.267 to 0.0.269 [\#15](https://github.com/geertmeersman/miwa/pull/15) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump danielchabr/pr-labels-checker from 3.2 to 3.3 [\#14](https://github.com/geertmeersman/miwa/pull/14) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v0.1.8](https://github.com/geertmeersman/miwa/tree/v0.1.8) (2023-05-16)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.1.7...v0.1.8)

**Merged pull requests:**

- Discord webhook [\#13](https://github.com/geertmeersman/miwa/pull/13) ([geertmeersman](https://github.com/geertmeersman))

## [v0.1.7](https://github.com/geertmeersman/miwa/tree/v0.1.7) (2023-05-16)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.1.6...v0.1.7)

**Merged pull requests:**

- Discord webhook [\#12](https://github.com/geertmeersman/miwa/pull/12) ([geertmeersman](https://github.com/geertmeersman))

## [v0.1.6](https://github.com/geertmeersman/miwa/tree/v0.1.6) (2023-05-16)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.1.5...v0.1.6)

**Documentation:**

- Prerelease [\#7](https://github.com/geertmeersman/miwa/pull/7) ([geertmeersman](https://github.com/geertmeersman))
- Security advisory link updated [\#4](https://github.com/geertmeersman/miwa/pull/4) ([geertmeersman](https://github.com/geertmeersman))

**Merged pull requests:**

- Discord webhook [\#11](https://github.com/geertmeersman/miwa/pull/11) ([geertmeersman](https://github.com/geertmeersman))
- Bump ruff from 0.0.265 to 0.0.267 [\#10](https://github.com/geertmeersman/miwa/pull/10) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump danielchabr/pr-labels-checker from 3.1 to 3.2 [\#9](https://github.com/geertmeersman/miwa/pull/9) ([dependabot[bot]](https://github.com/apps/dependabot))
- Dev current [\#8](https://github.com/geertmeersman/miwa/pull/8) ([geertmeersman](https://github.com/geertmeersman))
- Prerelease [\#6](https://github.com/geertmeersman/miwa/pull/6) ([geertmeersman](https://github.com/geertmeersman))
- Prerelease [\#5](https://github.com/geertmeersman/miwa/pull/5) ([geertmeersman](https://github.com/geertmeersman))

## [v0.1.5](https://github.com/geertmeersman/miwa/tree/v0.1.5) (2023-05-11)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.1.4...v0.1.5)

## [v0.1.4](https://github.com/geertmeersman/miwa/tree/v0.1.4) (2023-05-11)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.1.3...v0.1.4)

## [v0.1.3](https://github.com/geertmeersman/miwa/tree/v0.1.3) (2023-05-11)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.1.2...v0.1.3)

## [v0.1.2](https://github.com/geertmeersman/miwa/tree/v0.1.2) (2023-05-06)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.1.1...v0.1.2)

**Merged pull requests:**

- Ruff config, Debug off & delivery method sensor simplified [\#3](https://github.com/geertmeersman/miwa/pull/3) ([geertmeersman](https://github.com/geertmeersman))

## [v0.1.1](https://github.com/geertmeersman/miwa/tree/v0.1.1) (2023-05-06)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/v0.1.0...v0.1.1)

**Merged pull requests:**

- Verzending correction for sensor class [\#2](https://github.com/geertmeersman/miwa/pull/2) ([geertmeersman](https://github.com/geertmeersman))

## [v0.1.0](https://github.com/geertmeersman/miwa/tree/v0.1.0) (2023-05-06)

[Full Changelog](https://github.com/geertmeersman/miwa/compare/5738c29a8f71cf01edb3bdfc2475b37a21a058e1...v0.1.0)

**Merged pull requests:**

- Bump ruff from 0.0.263 to 0.0.265 [\#1](https://github.com/geertmeersman/miwa/pull/1) ([dependabot[bot]](https://github.com/apps/dependabot))



\* *This Changelog was automatically generated by [github_changelog_generator](https://github.com/github-changelog-generator/github-changelog-generator)*
