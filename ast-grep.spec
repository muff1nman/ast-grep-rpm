# Repackages the upstream prebuilt release binary; no compilation happens.
# Bump Version (and reset Release) to pick up a new upstream release.

%global debug_package %{nil}
%global __strip /bin/true

Name:           ast-grep
Version:        0.51.4
Release:        1%{?dist}
Summary:        CLI tool for code structural search, lint and rewriting

License:        MIT
URL:            https://github.com/ast-grep/ast-grep
Source0:        %{url}/releases/download/%{version}/app-x86_64-unknown-linux-gnu.zip
Source1:        %{url}/releases/download/%{version}/app-aarch64-unknown-linux-gnu.zip
Source2:        https://raw.githubusercontent.com/ast-grep/ast-grep/%{version}/LICENSE

ExclusiveArch:  x86_64 aarch64
BuildRequires:  unzip

%description
ast-grep is an abstract-syntax-tree based tool to search code by pattern,
lint it and rewrite it at large scale.

Only the ast-grep binary is shipped: upstream's "sg" alias would conflict
with /usr/bin/sg from shadow-utils.

%prep
%setup -q -c -T
%ifarch x86_64
unzip -q %{SOURCE0}
%endif
%ifarch aarch64
unzip -q %{SOURCE1}
%endif
cp -p %{SOURCE2} LICENSE

%build
./ast-grep --version

%install
install -Dpm 0755 ast-grep %{buildroot}%{_bindir}/ast-grep
install -d %{buildroot}%{bash_completions_dir} \
           %{buildroot}%{zsh_completions_dir} \
           %{buildroot}%{fish_completions_dir}
./ast-grep completions bash > %{buildroot}%{bash_completions_dir}/ast-grep
./ast-grep completions zsh  > %{buildroot}%{zsh_completions_dir}/_ast-grep
./ast-grep completions fish > %{buildroot}%{fish_completions_dir}/ast-grep.fish

%files
%license LICENSE
%{_bindir}/ast-grep
%{bash_completions_dir}/ast-grep
%{zsh_completions_dir}/_ast-grep
%{fish_completions_dir}/ast-grep.fish

%changelog
* Sat Dec 19 2026 Andrew DeMaria - 0.51.4-1
- Initial package of upstream prebuilt binary
