<?php
// Runs bgERP's own camt.053 parser on each statement and prints the bank
// register rows it produces. The parser is unchanged. The classes below replace
// only what it asks the rest of bgERP for: whose account the statement is for.

error_reporting(E_ALL);
set_error_handler(function ($level, $message, $file, $line) {
    throw new ErrorException($message, 0, $level, $file, $line);
});

$config = json_decode(file_get_contents('/experiment/scenarios.json'), true);

class core_BaseClass
{
}
class bank_Accounts
{
    public static function fetchByIban($iban)
    {
        return $iban === $GLOBALS['config']['company_iban'] ? (object) array('id' => 1) : false;
    }
}
class bank_OwnAccounts
{
    public static function fetch($where)
    {
        return (object) array('id' => 1);
    }

    public static function getDefaultCurrency($id, $date, $code)
    {
        return 'EUR';
    }
}
class bank_Register
{
    public static function fetch($where)
    {
        return false; // No earlier imports.
    }
}

require '/bgerp/XmlParser.class.php';
require '/bgerp/ImportFiles.class.php';
require '/bgerp/ParserIso20022.class.php';

$observations = array();
foreach (glob('/experiment/inputs/camt.053.*') as $folder) {
    foreach ($config['scenarios'] as $scenario) {
        $result = payment_ParserIso20022::getRecs(file_get_contents("{$folder}/{$scenario['id']}.xml"));
        $observations[] = array(
            'scenario' => $scenario['id'],
            'message' => basename($folder),
            'rows' => $result->recs,
            'warnings' => $result->warnings,
            'errors' => $result->errors,
        );
    }
}
echo json_encode(array('bgerp_commit' => getenv('BGERP_COMMIT'), 'observations' => $observations), JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_THROW_ON_ERROR);
