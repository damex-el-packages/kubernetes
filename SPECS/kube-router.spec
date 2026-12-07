%define autochangelog * %(date -u +"%%a %%b %%d %%Y") Roman Kuzmitskii <el-packages@damex.org> - %{version}-%{release}\
- History: https://github.com/damex-el-packages/kubernetes/commits/production
%define debug_package %{nil}

Name: kube-router
Version: 2.12.1
Release: 1%{?dist}
Summary: a turnkey solution for Kubernetes networking
License: Apache-2.0
URL: https://www.kube-router.io
Source: https://github.com/cloudnativelabs/kube-router/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
%{?systemd_requires}
BuildRequires: golang >= 1.27.0, golang < 1.28.0
BuildRequires: go-rpm-macros

%description
Kube-router is a turnkey solution for Kubernetes networking with aim to provide operational simplicity and high performance.

%prep
%autosetup

%build
export GOFLAGS=-buildvcs=false
export GO111MODULE=on
go mod download
%gobuild -o $(pwd)/kube-router ./cmd/kube-router

%install
%{__install} -d %{buildroot}%{_bindir}
%{__install} -d %{buildroot}%{_unitdir}
%{__install} -d %{buildroot}%{_sysconfdir}/default
%{__install} -d %{buildroot}%{_sysconfdir}/kube-router
%{__install} -m 755 kube-router %{buildroot}%{_bindir}/kube-router
%{__cat} <<EOF > %{buildroot}%{_unitdir}/kube-router.service
[Unit]
Description=a turnkey solution for Kubernetes networking
Documentation=%{url}

[Service]
User=root
Group=root
EnvironmentFile=%{_sysconfdir}/default/kube-router
ExecStart=%{_bindir}/kube-router \$ARGUMENTS
LimitNOFILE=65535
OOMScoreAdjust=-1000
Restart=always
RestartSec=5s
StartLimitInterval=0
StartLimitBurst=0
Slice=kubernetes.slice

[Install]
WantedBy=multi-user.target
EOF

%{__cat} <<EOF > %{buildroot}%{_sysconfdir}/default/kube-router
ARGUMENTS=""
EOF

%post
%systemd_post kube-router.service

%preun
%systemd_preun kube-router.service

%postun
%systemd_postun kube-router.service

%files
%dir %{_sysconfdir}/kube-router
%{_bindir}/kube-router
%{_unitdir}/kube-router.service
%config(noreplace) %{_sysconfdir}/default/kube-router

%changelog
%autochangelog
