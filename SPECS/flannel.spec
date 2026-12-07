%define autochangelog * %(date -u +"%%a %%b %%d %%Y") Roman Kuzmitskii <el-packages@damex.org> - %{version}-%{release}\
- History: https://github.com/damex-el-packages/kubernetes/commits/production
%define debug_package %{nil}

Name: flannel
Version: 0.28.11
Release: 1%{?dist}
Summary: simple and easy way to configure a layer 3 network fabric designed for Kubernetes
License: Apache-2.0
URL: https://github.com/flannel-io/flannel
Source: https://github.com/flannel-io/flannel/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildRequires: golang >= 1.27.0, golang < 1.28.0
BuildRequires: go-rpm-macros

%description
Flannel is a simple and easy way to configure a layer 3 network fabric designed for Kubernetes.

%prep
%autosetup

%build
export GOFLAGS=-buildvcs=false
export GO111MODULE=on
go mod download
%gobuild -o $(pwd)/flanneld .

%install
%{__install} -d %{buildroot}%{_bindir}
%{__install} -m 755 flanneld %{buildroot}%{_bindir}/flanneld

%files
%{_bindir}/flanneld

%changelog
%autochangelog
