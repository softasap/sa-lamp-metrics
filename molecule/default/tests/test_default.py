import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_php_cli_installed(host):
    assert host.package('php-cli').is_installed


def test_phpcs_installed(host):
    assert host.file('/usr/local/bin/phpcs').is_file


def test_phpcbf_installed(host):
    assert host.file('/usr/local/bin/phpcbf').is_file


def test_phpmd_installed(host):
    assert host.file('/usr/local/bin/phpmd').is_file
