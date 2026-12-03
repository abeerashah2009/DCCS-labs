const ports = { 5020/tcp } &redef;
event zeek_init()
    {
    Analyzer::register_for_ports(Analyzer::ANALYZER_MODBUS, ports);
    }
