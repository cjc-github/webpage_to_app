pip install -r requirements.txt

echo "Setting QT_QPA_PLATFORM to wayland in ~/.bashrc"

if ! grep -Fxq "export QT_QPA_PLATFORM=wayland" ~/.bashrc
then
    echo 'export QT_QPA_PLATFORM=wayland' >> ~/.bashrc
fi