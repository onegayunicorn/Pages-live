# Rollback archive

These files are the original supplied sources retained before integration:

- `plate-laboratory-original.html`
- `oscillator_server-original.py`

They are not published by the Pages build. The complete repository source can be packaged after validation with:

```sh
zip -qr Pages-live-plate-laboratory-release.zip . -x '.git/*' 'dist/*'
```
