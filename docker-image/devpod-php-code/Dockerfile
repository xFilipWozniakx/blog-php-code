FROM mcr.microsoft.com/devcontainers/base:ubuntu-24.04

COPY --from=jdxcode/mise /usr/local/bin/mise /usr/local/bin/

# make sure mise is activated in both zsh and bash. Might be overridden by a user's dotfiles.
RUN echo 'eval "$(mise activate bash)"' >> /home/vscode/.bashrc && \
    echo 'eval "$(mise activate zsh)"' >> /home/vscode/.zshrc

# bring back manpages into my dev pod
RUN sed -i -E 's|^(path-exclude.*)|#\1|' /etc/dpkg/dpkg.cfg.d/excludes
RUN rm /usr/bin/man && dpkg-divert --rename --remove /usr/bin/man && apt update && apt install -y --reinstall man-db manpages && apt install -y manpages-posix manpages-dev wl-clipboard
RUN apt install -y libsdl2-2.0-0 libwayland-client0 libwayland-cursor0 libwayland-egl1
