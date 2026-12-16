# taskbar_toggler
 
Blendet die Windows-Taskleiste per Skript aus und wieder ein. Jeder Aufruf schaltet um: Ist die Taskleiste sichtbar, verschwindet sie. Ist sie versteckt, erscheint sie wieder und wird in den Vordergrund gesetzt.
 
Nützlich für Präsentationen, Vollbild-Arbeit oder Screenshots ohne Taskleiste.
 
## Voraussetzungen
 
- Windows
- Python 3
- [pywin32](https://pypi.org/project/pywin32/)
 
```bash
pip install pywin32
```
 
## Benutzung
 
```bash
python taskbar_hider.py
```
 
Einmal ausführen blendet aus, nochmal ausführen blendet ein.
 
### Per Tastenkürzel
 
1. Rechtsklick auf den Desktop → **Neu** → **Verknüpfung**.
2. Als Ziel eintragen, mit den eigenen Pfaden:
   ```
   pythonw.exe "C:\Pfad\zu\taskbar_hider.py"
   ```
   `pythonw.exe` statt `python.exe` verhindert, dass kurz ein Konsolenfenster aufgeht.
3. Verknüpfung benennen und speichern.
4. Rechtsklick auf die Verknüpfung → **Eigenschaften** → Feld **Tastenkombination** anklicken und Kürzel drücken, z. B. `Strg + Alt + T`.
5. Mit **OK** bestätigen.
 
## So funktioniert es
 
Das Skript sucht das Fenster der Taskleiste über ihren Klassennamen `Shell_TrayWnd` und schaltet dessen Sichtbarkeit mit `ShowWindow` um. Beim Einblenden setzt es die Taskleiste zusätzlich mit `SetWindowPos` auf „immer im Vordergrund“.
 
## Einschränkungen
 
- Betrifft nur die Taskleiste des Hauptbildschirms. Taskleisten auf weiteren Monitoren (`Shell_SecondaryTrayWnd`) bleiben sichtbar.
- Der Zustand hält, bis das Skript erneut läuft oder der Windows-Explorer neu startet.
- Windows weiß nichts vom Ausblenden. Maximierte Fenster nutzen den frei gewordenen Platz deshalb unter Umständen nicht.
 
