%define debug_package %{nil}

Name: etcd
Version: 3.6.16
Release: 1%{?dist}
Summary: distributed key-value store
License: Apache-2.0
URL: https://etcd.io
Source: https://github.com/etcd-io/etcd/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
%{?systemd_requires}
Requires(pre): shadow-utils
BuildRequires: golang >= 1.26.0, golang < 1.27.0
BuildRequires: go-rpm-macros

%package -n etcd-etcdctl
Summary: Command line client for etcd

%package -n etcd-etcdutl
Summary: Command line administration utility for etcd

%package -n etcd-benchmark
Summary: Official benchmarking tool for etcd clusters

%package -n etcd-dump-db
Summary: Tool to inspect etcd db files

%package -n etcd-dump-logs
Summary: Tool to dump the log from data directory

%package -n etcd-dump-metrics
Summary: Provides metrics for the latest main branch, a given endpoint, or version

%description
%description -n etcd-etcdctl
%description -n etcd-etcdutl
%description -n etcd-benchmark
%description -n etcd-dump-db
%description -n etcd-dump-logs
%description -n etcd-dump-metrics

%prep
%autosetup

%build
export GOFLAGS=-buildvcs=false
export GO111MODULE=on
go mod download
go mod download -C server
cd server
%gobuild -o ../etcd .
cd ..
go mod download -C etcdctl
cd etcdctl
%gobuild -o ../etcd-etcdctl .
cd ..
go mod download -C etcdutl
cd etcdutl
%gobuild -o ../etcd-etcdutl .
cd ..
%gobuild -o $(pwd)/benchmark ./tools/benchmark
%gobuild -o $(pwd)/etcd-dump-db ./tools/etcd-dump-db
%gobuild -o $(pwd)/etcd-dump-logs ./tools/etcd-dump-logs
%gobuild -o $(pwd)/etcd-dump-metrics ./tools/etcd-dump-metrics

%install
%{__install} -d %{buildroot}%{_sharedstatedir}/etcd
%{__install} -d %{buildroot}%{_bindir}
%{__install} -d %{buildroot}%{_sysconfdir}/default
%{__install} -d %{buildroot}%{_sysconfdir}/etcd
%{__install} -d %{buildroot}%{_unitdir}
%{__install} -m 755 etcd %{buildroot}%{_bindir}/etcd
%{__install} -m 755 etcd-etcdctl %{buildroot}%{_bindir}/etcdctl
%{__install} -m 755 etcd-etcdutl %{buildroot}%{_bindir}/etcdutl
%{__install} -m 755 benchmark %{buildroot}%{_bindir}/benchmark
%{__install} -m 755 etcd-dump-db %{buildroot}%{_bindir}/etcd-dump-db
%{__install} -m 755 etcd-dump-logs %{buildroot}%{_bindir}/etcd-dump-logs
%{__install} -m 755 etcd-dump-metrics %{buildroot}%{_bindir}/etcd-dump-metrics
%{__cat} <<EOF > %{buildroot}%{_unitdir}/etcd.service
[Unit]
Description=distributed key-value store
Documentation=https://etcd.io

[Service]
User=etcd
Group=etcd
EnvironmentFile=%{_sysconfdir}/default/etcd
ExecStart=%{_bindir}/etcd \$ARGUMENTS
SendSIGKILL=no
OOMScoreAdjust=-1000
Restart=always
RestartSec=5s
StartLimitInterval=0
StartLimitBurst=0
Type=notify

[Install]
WantedBy=multi-user.target
EOF
%{__cat} <<EOF > %{buildroot}%{_sysconfdir}/default/etcd
ARGUMENTS="--data-dir=%{_sharedstatedir}/etcd"
EOF
%{__cat} <<EOF > %{buildroot}%{_sysconfdir}/etcd/etcd.yml
---
EOF
%{__install} -d %{buildroot}%{_sysusersdir}
%{__cat} <<EOF > %{buildroot}%{_sysusersdir}/etcd.conf
u etcd - "etcd" %{_sharedstatedir}/etcd /sbin/nologin
EOF

%pre
%sysusers_create_compat %{_sysusersdir}/etcd.conf

%post
%systemd_post etcd.service

%preun
%systemd_preun etcd.service

%postun
%systemd_postun etcd.service

%files
%defattr(-,root,root,-)
%{_bindir}/etcd
%dir %{_sysconfdir}/etcd
%config(noreplace) %{_sysconfdir}/etcd/etcd.yml
%{_unitdir}/etcd.service
%config(noreplace) %{_sysconfdir}/default/etcd
%{_sysusersdir}/etcd.conf
%dir %attr(755, etcd, etcd)%{_sharedstatedir}/etcd

%files -n etcd-etcdctl
%defattr(-,root,root,-)
%{_bindir}/etcdctl

%files -n etcd-etcdutl
%defattr(-,root,root,-)
%{_bindir}/etcdutl

%files -n etcd-benchmark
%defattr(-,root,root,-)
%{_bindir}/benchmark

%files -n etcd-dump-db
%defattr(-,root,root,-)
%{_bindir}/etcd-dump-db

%files -n etcd-dump-logs
%defattr(-,root,root,-)
%{_bindir}/etcd-dump-logs

%files -n etcd-dump-metrics
%defattr(-,root,root,-)
%{_bindir}/etcd-dump-metrics

%changelog
* %(date -u +"%%a %%b %%d %%Y") Roman Kuzmitskii <el-packages@damex.org> - %{version}-%{release}
- History: https://github.com/damex-el-packages/kubernetes/commits/production
